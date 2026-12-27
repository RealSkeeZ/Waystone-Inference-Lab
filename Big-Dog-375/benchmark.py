"""Run the ten-take sales workload against a local qwen4_fast OpenAI endpoint."""
import argparse
import json
from pathlib import Path
import time
from urllib.request import build_opener, ProxyHandler, Request, HTTPRedirectHandler

from grade import FIXTURE, grade

INPUTS = ("RULES.md", "sales.csv", "corrections.txt")
OUTPUT = "summary.json"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def tool(name, description, properties):
    return {
        "type": "function",
        "function": {
            "name": name, "description": description,
            "parameters": {
                "type": "object", "properties": properties,
                "required": list(properties), "additionalProperties": False,
            },
        },
    }


PATH = {"type": "string", "description": "Filename relative to the task folder."}
TOOLS = [
    tool("read_file", "Read a task file.", {"path": PATH}),
    tool("write_file", "Write the requested summary.", {"path": PATH, "content": {"type": "string"}}),
]


def run_tool(folder, name, args):
    path = args.get("path")
    if name == "read_file" and path in (*INPUTS, OUTPUT):
        file = folder / path
        return file.read_text() if file.is_file() else "File does not exist."
    if name == "write_file" and path == OUTPUT and isinstance(args.get("content"), str):
        (folder / OUTPUT).write_text(args["content"])
        return "Wrote summary.json."
    return "Use the supplied input filenames and write only summary.json."


def take(folder, complete):
    folder.mkdir()
    for filename in INPUTS:
        (folder / filename).write_bytes((FIXTURE / filename).read_bytes())
    messages = [
        {"role": "system", "content": (
            "Use only the project files. Use relative paths. "
            "For file tasks, call the tools and verify writes with read_file before reporting success."
        )},
        {"role": "user", "content": (FIXTURE / "prompt.txt").read_text()},
    ]
    start = time.monotonic()
    steps = []
    finished = False
    for _ in range(40):
        response = complete(messages, TOOLS)
        choice = response["choices"][0]
        message = choice["message"]
        calls = message.get("tool_calls") or []
        usage = response["usage"]
        timings = response.get("timings", {})
        steps.append({
            "generated_tokens": usage["completion_tokens"],
            "decode_tok_s": timings.get("decode_tokens_per_second"),
            "tool_names": [call["function"]["name"] for call in calls],
            "finish_reason": choice["finish_reason"],
        })
        if not calls:
            finished = choice["finish_reason"] == "stop"
            break
        messages.append(message)
        for call in calls:
            function = call["function"]
            try:
                args = json.loads(function["arguments"])
                result = run_tool(folder, function["name"], args) if isinstance(args, dict) else "Expected arguments object."
            except (TypeError, ValueError):
                result = "Invalid tool arguments."
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    seconds = time.monotonic() - start
    peak = max((s["decode_tok_s"] for s in steps
                if s["generated_tokens"] >= 200 and s["decode_tok_s"] is not None), default=None)
    checks = grade(folder / OUTPUT)
    return {"peak_decode_tok_s": peak, "whole_job_seconds": round(seconds, 3),
            "finished": finished, "passed": sum(checks.values()), "total": len(checks),
            "checks": checks, "steps": steps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the run receipts")
    parser.add_argument("--port", type=int, default=18385)
    parser.add_argument("--model", default="Qwen4-IQ3_XXS")
    parser.add_argument("--takes", type=int, default=10)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    if args.takes < 1 or not 1 <= args.port <= 65535:
        parser.error("provide positive takes and a valid port")
    opener = build_opener(ProxyHandler({}), NoRedirect())
    address = f"http://127.0.0.1:{args.port}/v1/chat/completions"

    def complete(messages, tools=(), max_tokens=12000):
        body = {"model": args.model, "messages": messages, "max_tokens": max_tokens,
                "temperature": 0, "top_p": 1, "top_k": 0, "stream": False}
        if tools:
            body["tools"] = tools
        if args.seed is not None:
            body["seed"] = args.seed
        request = Request(address, json.dumps(body).encode(), {"Content-Type": "application/json"})
        with opener.open(request, timeout=900) as response:
            return json.load(response)

    args.output.mkdir(parents=True)
    complete([{"role": "user", "content": "Say ready."}], max_tokens=200)
    passed = True
    with (args.output / "takes.jsonl").open("w", buffering=1) as receipt:
        for index in range(1, args.takes + 1):
            result = {"take": index, **take(args.output / f"take-{index:02}", complete)}
            receipt.write(json.dumps(result) + "\n")
            print(f"Take {index}: {result['peak_decode_tok_s']} tok/s, "
                  f"{result['whole_job_seconds']} s, {result['passed']}/{result['total']}")
            passed &= result["finished"] and result["passed"] == result["total"]
    return not passed


if __name__ == "__main__":
    raise SystemExit(main())
