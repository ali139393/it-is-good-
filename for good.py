try:
    g=['red','blue','pink','green','gray','purple','orange','yellow']
    i=input('رنگ را وارد کنيد ')
    r=input('رنگ را وارد کنيد ')
    e=input('رنگ را وارد کنيد ')
    w=input('رنگ را وارد کنيد ')
    ww=input('رنگ را وارد کنيد ')
    q=input('رنگ را وارد کنيد ')
    s=input('رنگ را وارد ')
    ss=input('رنگ را وارد کنيد ')
    g.append(i)
    g.append(r)
    g.append(e)
    g.append(w)
    g.append(ww)
    g.append(q)
    g.append(s)
    g.append(ss)
    k=1
    p=1
    l=0
    j=800
    import turtle as t
    while True:
        for o in g:
            t.pensize(j)
            t.color(o)
            t.speed(l)
            t.fd(k)
            t.rt(90)
            p=p+1
            k=k+1
            j=j-3
            if p==500:
                break
except:
    print('it is good')
    
    
