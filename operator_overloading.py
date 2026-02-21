class m:
    def __init__(self,v1,v2):
        self.v1=v1
        self.v2=v2
    def __mul__(self,other):
        m1=self.v1*other.v1
        m2=self.v2*other.v2
        s3=m(m1,m2)
        return s3
    def __str__(self):
        return str(self.v1)+" "+str(self.v2)
a=m(2,3)
b=m(4,5)
c=a*b
print(c)
    