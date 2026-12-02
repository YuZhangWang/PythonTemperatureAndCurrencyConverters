# @author: YuZhangWang
# @date: 2022-02-13 17:32:41
# @link: https://yuzhang.wang/

# 汇率兑换程序
def Transformation():
    while True:
        Temporary = eval(input("请输入需要转换的金额:"))
        Temporary1 = input("该金额是美元(D)还是人民币(R)？")
        if Temporary1 in {"D", "d"}:
            R = Temporary * 6
            print("转换后的金额为:%d￥" % R)
            break
        elif Temporary1 in {"R", "r"}:
            D = Temporary / 6
            print("转换后的金额为:%d＄" % D)
            break
        else:
            print("ERROR INPUT!")


Transformation()
