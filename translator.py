import streamlit as st

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', ' ']

col1, col2 = st.columns(2)

input = col1.text_area("Input").lower()
for letter in input:
    if not letter in letters:
        input = input.replace(letter, '')
input = input.split()
output = []
with open("fulldict.csv", encoding="utf-8") as dict:
    dict = dict.read()
    dict = dict.splitlines()
    for word in input:
        found = False
        for line in dict:
            index = line.find(",")
            if word == line[:index]:
                output.append(line[index+1:])
                found = True
        if not found:
            output.append("[No translation]")
output = " ".join(output)
container = col2.container(border=True)
container.header(output)