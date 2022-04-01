import urllib.request, urllib.parse, urllib.error
import xml.etree.ElementTree as ET
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input("Enter -")
uh= urllib.request.urlopen(url, context=ctx)


data= uh.read()
tree = ET.fromstring(data)
keyword= 'comments/comment'
counts = tree.findall(keyword)

total = 0
for tags in counts:
    c= tags.find('count')
    total = total + int(c.text)

print(total)