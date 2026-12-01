# Day 1: Palindrome Check

判断一个字符串是否为回文。

## 做法

1. 只保留字母和数字字符，并统一转成小写，忽略空格、标点和大小写。
2. 把清洗后的字符序列和它的逆序比较，相同就是回文，不同就不是。

时间复杂度 O(n)，n 为字符串长度。

## 运行方法

```bash
python3 day-01/palindrome_check.py
```

脚本内置了少量 `assert` 自测，运行通过时会输出
`All palindrome checks passed.` 以及几个示例的判断结果。
