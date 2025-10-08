import xlwings as xw
rawdata = xw.Book('rawdata.xlsx')
rawdatasht = rawdata.sheets['Sheet1']
output = xw.Book('mbti.xlsx')
outputdatasht = output.sheets['Sheet1']
outputcountsht=output.sheets['Sheet2']
for i in range(2,18):
    for j in range(2,18):
        outputdatasht.range((i, j)).value=0
        outputcountsht.range((i, j)).value=0
datacnt=int(rawdatasht.range((1,1)).value)
for i in range(2,datacnt+2):
    thismbti=int(rawdatasht.range((i, 1)).value)
    cnt=int(rawdatasht.range((i, 2)).value)-1
    for j in range(cnt):
        friendmbti=int(rawdatasht.range((i, 3 + j * 6)).value)
        closenesssum=int(outputdatasht.range((thismbti+1,friendmbti+1)).value)
        for k in range(1,6):
            closenesssum+=int(rawdatasht.range((i, 3 + j * 6 + k)).value)
        outputcountsht.range((thismbti+1,friendmbti+1)).value+=1
        outputdatasht.range((thismbti+1,friendmbti+1)).value=closenesssum
for i in range(2,18):
    for j in range(2,18):
        if outputcountsht.range((i, j)).value!=0:
            outputdatasht.range((i, j)).value/=outputcountsht.range((i, j)).value