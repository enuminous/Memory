"""Run the deterministic test suite and schema fixture check."""
import subprocess, sys

def main():
    a=subprocess.run([sys.executable,"-m","unittest","discover","-s","tests","-v"])
    if a.returncode: return a.returncode
    return subprocess.run([sys.executable,"-m","memory_lab.validate","fixtures/discrepancy-style-0001.json"]).returncode
if __name__=="__main__": raise SystemExit(main())
