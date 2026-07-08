import re
sss = "   hello"
aa = sss.lstrip()
print(f"sss: {sss}, aa: {aa}")
hh = "000012300"
dd = hh.lstrip('0')
print(f"hh: {hh}, dd: {dd}")

def log(tag, s):
    print(f"{tag} {s}")

def myAtoi(self, s: str) -> int:
    minx, maxx = -2 ** 31, 2 ** 31 - 1
    log(s, s)
    s = s.lstrip()
    flag = 1
    if s.find('-') != -1:
        flag = -1
    s = s.lstrip('-')
    log(s, s)
    s = s.lstrip('+')
    log(s, s)
    s = s.lstrip('0')
    log(s, s)
    a = re.match(r'\d+', s)
    log("a", a.group(0))
    log("s", s)
    return min(max(flag * int(a.group(0)), minx), maxx)


string1 = "反转字符串测试"
print(f"反转string1： {string1[::-1]}")

