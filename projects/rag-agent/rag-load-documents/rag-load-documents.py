def chunk_document(text, chunk_size, overlap):
    start=0
    step=chunk_size-overlap
    x=text.split()
    n=len(x)
    y=[]
    while(start<n ):
        end=start+chunk_size
        chunk=x[start:end]
        res=" ".join(chunk)
        y.append(res)
        if(end>=n):
            break
        start+=step
    return y
        