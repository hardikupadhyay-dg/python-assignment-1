class ReverseIter:
    def __init__(self,dataList):
        self.dataList=dataList
        self.index=len(dataList)
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if(self.index==0):
            raise StopIteration
        self.index-=1
        return self.dataList[self.index]
list1=[10,20,30,40,50]
reverseIter=ReverseIter(list1)

for val in reverseIter:
    print(f'the reversed elements are',val)












