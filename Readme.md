## Msin
- Pasha has pickpocketed someone. Since it is close to the New Year, he decides to buy the items for Haft-Seen on his way home. However, when he arrives at the Haft-Seen shop (!), he realizes that he doesn’t remember m of the Seen items and doesn’t know what to buy. Now Pasha asks you to suggest m items of Seen however you like. Note that the words you suggest must contain only lowercase English letters, must start with the letter 's', and you must not repeat any word. Other than these conditions, there are no restrictions on the suggested Seen items.
### Instruction
The input consists of a single line containing a natural number m.\
The output must contain m lines, and in each line print one lowercase English word that starts with the letter s.
## Example
Input:\
2\
Output:\
Samanu\
Coin
## Link to Site:https://quera.org/problemset/28947
---
---
## Oh nice, no one’s here!
Mahdi, who is tired of coding, does not like his name to be used in questions that require programming. Some time ago, Mahdi realized that Pouyan (who is an overweight teenager) and two of his friends, without his knowledge, had written several problem statements for a contest on Quera and had used him as the main character of their stories. This does not fit Mahdi’s standards, so he is trying his best to change those problem statements.

These three people — Pouyan and two of his friends — each go to Quera on several days of the week. At the beginning of the week, Mahdi asked them which days they would be at Quera. He wants to know on how many days of the week he can go to Quera when none of these people are there, so that he can freely modify the problem statements as he wishes. Now, Mahdi gives you the schedule of the days on which these three people go to Quera, and you must determine how many days in this week Mahdi can spend editing those problem statements.
### Instruction
The days of the week on which each of these people goes to Quera are given in the following format:\
The description of the days for each of the three people is provided in two lines (so the input consists of 6 lines in total).\
In the first line of each description, the number of days that the person goes to Quera during the week is given.\
In the next line, the names of the days on which the person goes to Quera are listed.\
It is guaranteed that the number given in the first line of each description is equal to the number of day names listed in the second line, and the name of a day of the week appears at most once in each description.\
It is also guaranteed that each of these people goes to Quera on at least one day of the week.
- The names of the days of the week are:\
```Saturday```\
```Sunday```\
```Monday```\
```Tuesday```\
```Wednesday```\
```Thursday```\
```Friday```
- The output consists of a single integer representing the number of days on which none of these three people — Pouyan and his two friends — go to Quera, and Mahdi can use those days to modify the problem statements.
## Example
- Input:\
4\
Saturday Sunday Monday Tuesday\
1\
Thursday\
3\
Sunday Tuesday Thursday
- Output:\
  2\
  In this example, Mahdi can go and modify the problem statements on Wednesday and Friday.
## Link to Site: https://quera.org/problemset/3538
---
---
## Prime numbers
Write a program that takes two numbers, a and b, as input and prints all the prime numbers between them (including a and b).
### Instruction
- In the first line, the number a is given to you, and in the second line, the number b is given.
- Print the prime numbers between the two numbers in ascending order, each on a separate line.
## Example
- Input:\
4\
13
- Output:\
5\
7\
11\
13
## Link to Site: https://quera.org/problemset/293
---
---
## strict diet
Lite, who had long been in love with Fite, recently realized that Fite doesn’t care about him because of Lite’s excessive weight. Therefore, Lite decided to bring his weight and physique to Fite’s ideal as soon as possible.
After much consultation, Lite concluded that he must never eat foods whose health labels are considered dangerous.\
The health label provides information about sugar, fat, salt, trans fatty acids, and protein.\
A health label is considered dangerous if at least one of the following conditions is met:
- At least three items are red.
- At least two items are red and at least two items are yellow.
- All items are yellow or red.

Since Lite has been a tech enthusiast since childhood, he wants to write a program for his smartwatch that warns him when buying these foods. But these days, his mind is so preoccupied with Fite that he can’t focus, so he asks for your help in writing this program.
### Instruction
The input consists of a single line containing the health label as a string of five characters:\
```R``` represents red\
```Y``` represents yellow\
```G``` represents green.

If the input label is dangerous:\
print the phrase:\
```don’t eat, Lite```\
Otherwise, print:\
```stay relaxed```
## Example
- Input:\
```GGGGG```
-  Output:\
```stay relaxed```
## Link to Site: https://quera.org/problemset/20256?tab=description
---
---
## Vision test
- Mohammad Reza, who has taken the entrance exam, wants to participate in all programming contests on Quera. However, he is currently busy conducting vision tests for driving license applicants.
Mohammad Reza places an English word two meters away from the applicant, and the applicant must copy it exactly. Then, Mohammad Reza tells the applicant the number of incorrectly written letters as a measure of their vision accuracy.
Since Mohammad Reza is in a hurry to take part in the Quera contest, so he decided to carry out the vision tests using a computer program. Therefore, he has requested a program that takes as input the original word and the word written by the applicant, and outputs the number of mistakes made by the applicant.
### Instruction
1. The first line of input contains an integer n, representing the number of letters in the words.
2. The second line contains a string of uppercase and lowercase English letters, representing the word placed in front of the applicant.
3. The third line contains a string of uppercase and lowercase English letters, representing the word written by the applicant.
4. The only line of output should contain a non-negative integer equal to the number of letters the student wrote incorrectly.
## Example
- Input:\
```3```\
```ABC```\
```aBD```
- Output:\
```2```
## Link to Site: https://quera.org/problemset/2659