# تابعی بازگشتی بنویسید که n! را محاسبه کند
def fact(n):
    if n == 1:
        return 1
    else:
        return n * fact(n-1)
# تابعی بازگشتی بنویسید که حاصل ضرب دو عدد a,b را محاسبه کند
def zarb(a,b):
    if b==1:
        return a
    return zarb(a,b-1)+a
# تابعی بازگشتی بنویسید که حاصل تقسیم صحیح a بر b را محاسبه کند
def taqsim(a,b):
    if a<b:
        return 0
    return taqsim(a-b,b)+1