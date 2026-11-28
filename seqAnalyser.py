import sys

def seqFunc(seqString):
    
    seqList = list()

    if not seqString:
        seqList=[]
        return 
        

    for i in seqString:
            if i in ('A','C','T','G'):
                seqList.append(i)
            else: return seqList
    return seqList
   
def lengthAndCount(seqList):
    freq ={'A':0, 'T': 0, 'G': 0, 'C':0}
    for i in seqList:
        freq[i] = freq.get(i,0) + 1
    return freq , len(seqList)


def percentage(seqList):
    x , y = lengthAndCount(seqList)
    if y !=0:
        
        for key,value in x.items():
            indv_result = (value/y)*100
            print(f"{key}:{indv_result:.2f}%")
        
        gc = ((x['G'] + x['C'])/y)*100
        at = ((x['A'] + x['T'])/y)*100

        print(f"GC percent:{gc:.2f}%")
        print(f"AT percent:{at:.2f}%")

    else: print("Invalid sequence.")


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

def combine_result(c_seq):
    p = seqFunc(c_seq)
    
    if not p: 
        print("Invalid\n")
        return
    
    percentage(p)
    print(f"original sequence:{''.join(p)}")
    for j in comple_reverse(p):
        print("".join(j))
    print("_"*20)




# x = seqFunc(seqString="")
filename = "sequences.fasta"
try:
    with open(filename, "r") as file:

        if not file.read().strip():
            sys.exit("Error: The file is empty.")
        file.seek(0) 
        
        
        
        seq_parts = []
        for line in file:
            line = line.strip()

            if line.startswith(">"): 

                if seq_parts:
                    combine_result("".join(seq_parts))
                    
                    seq_parts=[]
                print(line[1:])
                    
                    
                  
                
            else:
                seq_parts.append(line.upper()) 


        

        if seq_parts:    
            combine_result("".join(seq_parts))
            seq_parts =[]


        
except FileNotFoundError:
    sys.exit(f"Error: The file '{filename}' was not found.")





