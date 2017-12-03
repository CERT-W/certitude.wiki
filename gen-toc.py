#!/usr/bin/python

import sys

def gentoc(filename):

    toc = []

    f = open(filename, 'rb')
    lines = f.read().splitlines()
    f.close()

    skipline = False
    for line in lines:
        if not skipline:
            if line[:5]=='#### ':
                toc.append((line[5:], 2))
            elif line[:4]=='### ':
                toc.append((line[4:], 1))
            elif line[:3]=='## ':
                toc.append((line[3:], 0))
                
        if line.count('`')%2==1:
            skipline = not skipline
            
    return toc
    
    
def sanitize(name):
    return name.replace(' ', '-').replace('(','').replace(')','').replace('=','').replace(':','').lower()
    

if __name__=='__main__':
    if len(sys.argv)<2:
        print 'Usage: %s <file.md>' % sys.argv[0]
        sys.exit(0)
        
    filename = sys.argv[1]
    toc = gentoc(filename)
    
    print '## Table of contents'
    for name, lvl in toc:
        print '%s* [%s](#%s)' % ('  '*lvl, name, sanitize(name))