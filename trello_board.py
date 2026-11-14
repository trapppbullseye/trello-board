#!/usr/bin/env python3
"""Python Trello board and card client"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Python Trello board and card client")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("trello-board v0.1.0");return
 print(f"[21:09] trello-board ready")
if __name__=="__main__":main()
