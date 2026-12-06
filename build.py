s=open('src.html').read().replace('__DATA__',open('work/items.json').read())
open('index.html','w').write(s)
