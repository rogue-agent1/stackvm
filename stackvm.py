#!/usr/bin/env python3
"""Stack-based virtual machine with bytecode execution."""
import argparse, sys
OPS = {"PUSH":0,"POP":1,"ADD":2,"SUB":3,"MUL":4,"DIV":5,"MOD":6,"DUP":7,"SWAP":8,"OVER":9,
       "ROT":10,"PRINT":11,"HALT":12,"JMP":13,"JZ":14,"JNZ":15,"CMP":16,"LOAD":17,"STORE":18,"NOP":19}
class VM:
    def __init__(self): self.stack=[]; self.mem={}; self.pc=0
    def run(self, program):
        while self.pc < len(program):
            op = program[self.pc]; self.pc += 1
            if op == "PUSH": self.stack.append(int(program[self.pc])); self.pc += 1
            elif op == "POP": self.stack.pop()
            elif op == "ADD": b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a+b)
            elif op == "SUB": b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a-b)
            elif op == "MUL": b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a*b)
            elif op == "DIV": b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a//b)
            elif op == "MOD": b,a = self.stack.pop(), self.stack.pop(); self.stack.append(a%b)
            elif op == "DUP": self.stack.append(self.stack[-1])
            elif op == "SWAP": self.stack[-1], self.stack[-2] = self.stack[-2], self.stack[-1]
            elif op == "OVER": self.stack.append(self.stack[-2])
            elif op == "ROT": self.stack[-3], self.stack[-2], self.stack[-1] = self.stack[-2], self.stack[-1], self.stack[-3]
            elif op == "PRINT": print(self.stack.pop())
            elif op == "HALT": break
            elif op == "JMP": self.pc = int(program[self.pc])
            elif op == "JZ": addr = int(program[self.pc]); self.pc = addr if self.stack.pop() == 0 else self.pc + 1
            elif op == "JNZ": addr = int(program[self.pc]); self.pc = addr if self.stack.pop() != 0 else self.pc + 1
            elif op == "STORE": k = program[self.pc]; self.pc += 1; self.mem[k] = self.stack.pop()
            elif op == "LOAD": k = program[self.pc]; self.pc += 1; self.stack.append(self.mem.get(k, 0))
def main():
    p = argparse.ArgumentParser(); p.add_argument("file")
    a = p.parse_args()
    tokens = open(a.file).read().split()
    VM().run(tokens)
if __name__ == "__main__": main()
