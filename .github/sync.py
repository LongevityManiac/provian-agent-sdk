"""Copy only the public MIT SDK Git tree, without running upstream code."""
import json
import subprocess
import sys

SOURCE = "https://github.com/LongevityManiac/provian.git"

def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data).rstrip(b"\n")

def mirror_tree(commit):
    tree = git("rev-parse", commit + ":provian-agent-sdk").decode()
    if git("rev-parse", tree + ":LICENSE") != git("rev-parse", "HEAD:LICENSE"):
        sys.exit("SDK license changed. Review before publishing.")
    package = json.loads(git("show", tree + ":package.json"))
    if package.get("name") != "@provian/agent-sdk" or package.get("license") != "MIT":
        sys.exit("Unexpected package identity or license")
    for entry in git("ls-tree", "-rz", tree).split(b"\0"):
        if entry and not entry.startswith((b"100644 blob ", b"100755 blob ")):
            sys.exit("Unexpected file type in SDK")
    for path, symbol in [("x402-signer", "signX402Payment"), ("x402-signer-svm", "signX402SvmPayment")]:
        if ("export async function " + symbol + "(").encode() not in git("show", f"{tree}:src/{path}.ts"):
            sys.exit("Review x402 signing API and listing evidence")
    rows = [r for r in git("ls-tree", "-z", "HEAD").split(b"\0") if r and r.split(b"\t", 1)[1] != b"sdk"]
    rows.append(f"040000 tree {tree}\tsdk".encode())
    result = git("mktree", "-z", data=b"\0".join(rows) + b"\0").decode()
    if git("rev-parse", result + ":sdk") != tree.encode():
        sys.exit("SDK tree mismatch")
    return result

if __name__ == "__main__":
    git("fetch", "--no-tags", "--depth=1", SOURCE, "refs/heads/master")
    source = git("rev-parse", "FETCH_HEAD").decode()
    result = mirror_tree(source)
    if result.encode() == git("rev-parse", "HEAD^{tree}"):
        print("SDK matches", source)
    else:
        commit = git("commit-tree", result, "-p", "HEAD", "-m",
                     "Sync SDK from https://github.com/LongevityManiac/provian/commit/" + source).decode()
        git("push", "origin", commit + ":refs/heads/main")
        print("Published", commit, "from", source)
