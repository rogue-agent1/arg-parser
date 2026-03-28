#!/usr/bin/env python3
"""Command-line argument parser (like argparse, from scratch)."""
import sys
class ArgParser:
    def __init__(self,name="",desc=""):
        self.name=name;self.desc=desc;self.args=[];self.positional=[]
    def add(self,*names,default=None,type=str,help="",required=False,action=None):
        self.args.append({"names":names,"default":default,"type":type,"help":help,"required":required,"action":action})
    def add_positional(self,name,type=str,help=""): self.positional.append({"name":name,"type":type,"help":help})
    def parse(self,argv=None):
        argv=argv or sys.argv[1:];result={};pos_idx=0;i=0
        for a in self.args: result[a["names"][-1].lstrip('-').replace('-','_')]=a["default"]
        while i<len(argv):
            matched=False
            for a in self.args:
                if argv[i] in a["names"]:
                    key=a["names"][-1].lstrip('-').replace('-','_')
                    if a["action"]=="store_true": result[key]=True
                    else: i+=1;result[key]=a["type"](argv[i])
                    matched=True;break
            if not matched:
                if argv[i]=='--help': self.print_help();sys.exit(0)
                elif pos_idx<len(self.positional):
                    p=self.positional[pos_idx]
                    result[p["name"]]=p["type"](argv[i]);pos_idx+=1
                else: print(f"Unknown argument: {argv[i]}");sys.exit(1)
            i+=1
        for a in self.args:
            key=a["names"][-1].lstrip('-').replace('-','_')
            if a["required"] and result.get(key) is None:
                print(f"Missing required: {a['names']}");sys.exit(1)
        return type('Args',(),result)()
    def print_help(self):
        print(f"Usage: {self.name}")
        if self.desc: print(f"\n{self.desc}\n")
        if self.positional:
            print("Positional:")
            for p in self.positional: print(f"  {p['name']:20s} {p['help']}")
        if self.args:
            print("Options:")
            for a in self.args:
                names=', '.join(a['names'])
                print(f"  {names:20s} {a['help']} (default: {a['default']})")
def main():
    p=ArgParser("demo","Demo argument parser")
    p.add_positional("input",help="Input file")
    p.add("-o","--output",default="out.txt",help="Output file")
    p.add("-n","--count",type=int,default=10,help="Count")
    p.add("-v","--verbose",action="store_true",default=False,help="Verbose")
    args=p.parse(["input.txt","-o","result.txt","-n","42","-v"])
    print(f"input={args.input}, output={args.output}, count={args.count}, verbose={args.verbose}")
if __name__=="__main__": main()
