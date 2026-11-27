import sys

def seqFunc(seqString):
    
    seqList = list()

    while not seqString:
        seqString = input("Enter the sequence:").strip().upper()
        if not seqString: print("Invalid length of the sequence.")

    for i in seqString:
            if i in ('A','C','T','G'):
                seqList.append(i)
            else: sys.exit("Invalid")
    return seqList
   
def lengthAndCount(seqList):
    freq ={'A':0, 'T': 0, 'G': 0, 'C':0}
    for i in seqList:
        freq[i] = freq.get(i,0) + 1
    return freq , len(seqList)


def percentage(seqList):
    x , y = lengthAndCount(seqList)
    for key,value in x.items():
       print(f"{key}:{(x.get(key, 0)/y)*100}")

    gc = ((x.get('G',0) + x.get('C',0))/y)*100
    at = ((x.get('A',0) + x.get('T',0))/y)*100

    print(f"GC percent:{gc}")
    print(f"AT percent:{at}")


def comple_reverse(seqList):
    comp_list = []
    for i in range(0,len(seqList)):
        if seqList[i] == 'A':
            comp_list.append('T')
           
        elif seqList[i] == 'G':
            comp_list.append('C')
           
        elif seqList[i] == 'T':
            comp_list.append('A')
           
        elif seqList[i] == 'C':
            comp_list.append('G')
        
            
    return comp_list , comp_list[::-1]



x = seqFunc(seqString="")
percentage(x)
print(f"original sequence:{''.join(x)}")
for j in comple_reverse(x):
    print("".join(j))
