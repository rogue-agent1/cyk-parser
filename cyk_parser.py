#!/usr/bin/env python3
"""cyk_parser - CYK parser for context-free grammars."""
import sys, json

def cyk(grammar, sentence):
    words=sentence.split(); n=len(words)
    table=[[set() for _ in range(n)] for _ in range(n)]
    # Fill terminals
    for i,w in enumerate(words):
        for lhs,rhs_list in grammar.items():
            for rhs in rhs_list:
                if rhs==[w]: table[i][i].add(lhs)
    # Fill non-terminals
    for length in range(2,n+1):
        for i in range(n-length+1):
            j=i+length-1
            for k in range(i,j):
                for lhs,rhs_list in grammar.items():
                    for rhs in rhs_list:
                        if len(rhs)==2:
                            if rhs[0] in table[i][k] and rhs[1] in table[k+1][j]:
                                table[i][j].add(lhs)
    return 'S' in table[0][n-1], table

def display_table(table, words):
    n=len(words)
    print(f"  {'':>8}", end='')
    for w in words: print(f"{w:>8}", end='')
    print()
    for i in range(n):
        print(f"  {words[i]:>8}", end='')
        for j in range(n):
            cell=','.join(sorted(table[i][j])) if table[i][j] else '.'
            print(f"{cell:>8}", end='')
        print()

def demo():
    grammar={'S':[['NP','VP']],'NP':[['Det','N'],['she']],'VP':[['V','NP'],['eats']],
             'Det':[['a'],['the']],'N':[['fish'],['fork']],'V':[['eats']]}
    sentences=["she eats a fish","the fish eats a fork"]
    for s in sentences:
        ok,table=cyk(grammar,s)
        print(f"\n  '{s}': {'✅ Valid' if ok else '❌ Invalid'}")
        display_table(table,s.split())

def main():
    args=sys.argv[1:]
    if not args or args[0]=='demo': demo()
    elif args[0]=='parse':
        grammar=json.loads(open(args[1]).read())
        ok,_=cyk(grammar,' '.join(args[2:]))
        print(f"{'✅ Valid' if ok else '❌ Invalid'}")

if __name__=='__main__': main()
