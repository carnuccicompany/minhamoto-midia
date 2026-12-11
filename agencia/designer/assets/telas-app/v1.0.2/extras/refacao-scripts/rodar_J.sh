#!/bin/sh
# Refaz a família J inteira (telas da Titan em /tmp/telas-titan entram sozinhas)
cd /home/claude/refazer/edit && for s in j01 j02 j04 jgen jesp; do python3 ../final/_scripts/$s.py; done
