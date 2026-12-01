#!/bin/bash
# usage: dl.sh ID URL
curl -s -o clips/$1.mp4.tmp "$2" && mv clips/$1.mp4.tmp clips/$1.mp4 && echo "$1 $2" >> clipurls.txt
