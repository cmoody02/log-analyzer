#Charles M.  Moody
#analyze file for word,lin, and character count
import sys

#set variable filename to argument
filename = sys.argv[1]
char_count=0
word_count=0
number=0
terms = {}
with open(filename) as f: #open file and close autimatically when block ends
	for number, line in enumerate(f, start=1): #loop through file one line at a time
		words= line.split() #splits line into word list
		for word in words:
			terms[word] = terms.get(word,0) + 1
		word_count+=len(words) #get word length, add to total
		char_count+=len(line) #get char amount in line, add to total
by_count = sorted(terms.items(), key=lambda pair: pair[1], reverse=True)
print("File:", filename)
print("Lines:", number)
print("Words:", word_count)
print("Characters:", char_count)
for word, count in by_count[:10]:
	print("Word:",word,"Appeared:", count)

