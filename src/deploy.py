R='/home/claude/reisen-cooking-club/'
o=open(R+'index.html').read();head=o[:o.index('<title>')]
n=open('reisen-cooking-club.html').read().replace('url(fonts/','url(').rstrip('\n')
i=n.rindex('</style>',0,n.index('<script'))+8
open(R+'index.html','w').write(head+n[:i]+'\n</head>\n<body>'+n[i:]+'\n</body>\n</html>\n')
import shutil;shutil.copy('t.html',R+'src/t.html')
