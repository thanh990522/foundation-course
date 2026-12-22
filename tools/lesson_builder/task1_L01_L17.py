# -*- coding: utf-8 -*-
"""Writing Task 1 (IELTS Academic style chart, basic level) for L01–L17 and the Review page.
These lessons have no content_NN.py, so patch_task1.py writes this data into the lesson HTML.
All numbers are practice survey data (teacher's choice 21/12/2026), not real statistics.
Outline rows: (Part, What to write, Ask yourself, [keywords]); model = 4 paragraphs (intro / Overall / details / details)."""
from chart import task_text


def O(intro_kw, over_kw, d1, d1_kw, d2, d2_kw, d1_head='Details 1', d2_head='Details 2', intro_what=None, over_what=None, d1_ask=None, d2_ask=None):
    """Standard 4-row outline for a chart description."""
    return [
        ('Introduction', intro_what or 'One sentence: what does the chart show? Use your own words, do not copy the title.',
         'What does the chart show? Who answered?', intro_kw),
        ('Overview', over_what or 'Start with <b>Overall, …</b> Say the biggest and the smallest item. No numbers here.',
         'What is the main point? What is the most / least popular?', over_kw),
        (d1_head, d1, d1_ask or 'Which items are at the top? How many exactly?', d1_kw),
        (d2_head, d2, d2_ask or 'Which items are small? What is the same or different?', d2_kw),
    ]


W1 = {}

W1[1] = dict(
    sub='Task 1 · Hometowns of an English class (80–100 words)', h='Task 1 · Where are the students from?',
    task=task_text('The bar chart below shows the hometowns of the 30 students in an English class in Hanoi.'),
    chart=dict(kind='bar', title='Hometowns of the 30 students in an English class in Hanoi', unit='Number of students',
               what='students', cat_head='Hometown', cats=['Hanoi', 'Hai Phong', 'Nam Dinh', 'Hue', 'Da Nang'],
               series=[('Students', [12, 7, 5, 4, 2])], max=15, step=3),
    outline=O(['The bar chart shows …', 'the hometowns of …', 'the 30 students in …'],
              ['Overall, …', 'the biggest group is from …', 'the smallest group is from …'],
              'Give the numbers for the two or three biggest groups. Use <b>are from</b>.', ['Twelve students are from …', 'forty per cent of the class', '… students are from …, and … are from …'],
              'Give the numbers for the other cities and add them together.', ['Only … students are from …', 'just two students', 'Together, …']),
    model=['The bar chart shows the hometowns of the 30 students in an English class in Hanoi.',
           'Overall, the biggest group is from Hanoi, and the smallest group is from Da Nang.',
           'Twelve students are from Hanoi, and that is forty per cent of the class. Seven students are from Hai Phong, and five students are from Nam Dinh.',
           'Only four students are from Hue, and just two students are from Da Nang. Together, these two cities are the hometowns of only six students in the class.'],
    secs=900, mn=80, mx=100, extra=[6, 40])

W1[2] = dict(
    sub='Task 1 · Favourite family members (80–100 words)', h='Task 1 · Who is your favourite family member?',
    task=task_text('The bar chart below shows the favourite family members of the 25 students in Class 7B.'),
    chart=dict(kind='bar', title='Favourite family members of the 25 students in Class 7B', unit='Number of students',
               what='students', cat_head='Favourite family member', cats=['Mother', 'Father', 'Grandmother', 'Sister', 'Brother'],
               series=[('Students', [11, 6, 4, 3, 1])], max=12, step=2),
    outline=O(['The bar chart shows …', 'the favourite family members of …'],
              ['Overall, …', 'the most popular answer is …', 'the least popular answer is …'],
              'Give the numbers for the top two answers. Use <b>’s</b> and <b>their</b>.', ['Eleven students’ favourite … is their …', 'That is almost half of the class.', 'For six students, …'],
              'Give the numbers for the other answers.', ['… students’ favourite person is their …', 'Only one student’s …', 'his / her / their']),
    model=['The bar chart shows the favourite family members of the 25 students in Class 7B.',
           'Overall, the most popular answer is the students’ mothers, and the least popular answer is their brothers.',
           'Eleven students’ favourite family member is their mother, and that is almost half of the class. For six students, their father is their favourite person.',
           'Four students’ favourite person is their grandmother, and three students’ favourite person is their sister. Only one student’s favourite family member is his brother.'],
    secs=900, mn=80, mx=100)

W1[3] = dict(
    sub='Task 1 · Hair in Class 8C (80–100 words)', h='Task 1 · What kind of hair have they got?',
    task=task_text('The bar chart below shows what kind of hair the 28 students in Class 8C have got.'),
    chart=dict(kind='bar', title='Hair of the 28 students in Class 8C', unit='Number of students', what='students', cat_head='Hair',
               cats=['Short straight hair', 'Long straight hair', 'Long curly hair', 'Short curly hair'],
               series=[('Students', [13, 9, 4, 2])], max=14, step=2),
    outline=O(['The bar chart shows …', 'what kind of hair … have got'],
              ['Overall, …', '… is the most common', '… is the least common'],
              'Give the numbers for straight hair. Use <b>have got</b> + adjective + <b>hair</b>.', ['Thirteen students have got short straight hair.', 'almost half of the class', 'so straight hair is very popular'],
              'Give the numbers for curly hair and add them together.', ['Only four students have got …', 'just two students', 'Altogether, …']),
    model=['The bar chart shows what kind of hair the 28 students in Class 8C have got.',
           'Overall, short straight hair is the most common, and short curly hair is the least common.',
           'Thirteen students have got short straight hair, and that is almost half of the class. Nine students have got long straight hair, so straight hair is very popular in this class.',
           'Only four students have got long curly hair, and just two students have got short curly hair. Altogether, six students have got curly hair.'],
    secs=900, mn=80, mx=100, extra=[6])

W1[4] = dict(
    sub='Task 1 · Colours of school bags (80–100 words)', h='Task 1 · What colour is your school bag?',
    task=task_text('The bar chart below shows the colours of the school bags of the 30 students in Class 6A.'),
    chart=dict(kind='bar', title='Colours of the school bags of the 30 students in Class 6A', unit='Number of bags', what='bags',
               cat_head='Colour', cats=['Black', 'Blue', 'Pink', 'Red', 'Orange'], series=[('Bags', [12, 8, 5, 3, 2])], max=14, step=2),
    outline=O(['The bar chart shows …', 'the colours of the school bags of …'],
              ['Overall, … bags are the most popular', '… bags are the least popular'],
              'Give the numbers for the two most popular colours. Use <b>a</b> + colour + <b>bag</b>.', ['Twelve students have got a black bag.', 'eight students have got …', 'That is twenty bags in total.'],
              'Give the numbers for the other colours. Remember <b>an orange bag</b>.', ['Five students have got a pink bag.', 'Only two students have got an orange bag.', 'so orange is not a popular colour']),
    model=['The bar chart shows the colours of the school bags of the 30 students in Class 6A.',
           'Overall, black bags are the most popular, and orange bags are the least popular.',
           'Twelve students have got a black bag, and eight students have got a blue bag. That is twenty bags in total.',
           'Five students have got a pink bag, and three students have got a red bag. Only two students have got an orange bag, so orange is not a popular colour for bags in this class.'],
    secs=900, mn=80, mx=100, extra=[20])

W1[5] = dict(
    sub='Task 1 · Things in our bedrooms (80–100 words)', h='Task 1 · What is there in your bedroom?',
    task=task_text('The bar chart below shows the furniture and other things in the bedrooms of 30 students. Each bedroom can have more than one thing.'),
    chart=dict(kind='bar', title='Things in the bedrooms of 30 students', unit='Number of bedrooms (one bedroom can have more than one thing)',
               what='bedrooms', cat_head='Thing', cats=['A wardrobe', 'A lamp', 'A bookshelf', 'A mirror', 'A carpet'],
               series=[('Bedrooms', [26, 21, 15, 12, 5])], max=30, step=5),
    outline=O(['The bar chart shows …', 'the furniture and other things in …'],
              ['Overall, there is a … in most bedrooms', 'but there is a … in only a small number of them'],
              'Give the numbers for the three most common things. Use <b>There is a … in … bedrooms.</b>', ['There is a wardrobe in 26 of the 30 bedrooms.', 'There is also a …', 'half of the bedrooms'],
              'Give the numbers for the other things.', ['There are mirrors in …', 'There is a carpet in only …', 'the least common thing']),
    model=['The bar chart shows the furniture and other things in the bedrooms of 30 students.',
           'Overall, there is a wardrobe in most bedrooms, but there is a carpet in only a small number of them.',
           'There is a wardrobe in 26 of the 30 bedrooms, and there is a lamp in 21 bedrooms. There is also a bookshelf in half of the bedrooms.',
           'There are mirrors in twelve bedrooms, and there is a carpet in only five bedrooms. So, a carpet is the least common thing in the students’ bedrooms.'],
    secs=900, mn=80, mx=100)

W1[6] = dict(
    sub='Task 1 · Where our parents work (80–100 words)', h='Task 1 · Where do their parents work?',
    task=task_text('The bar chart below shows where the 40 parents of 20 students in Class 9A work.'),
    chart=dict(kind='bar', title='Workplaces of the 40 parents of 20 students in Class 9A', unit='Number of parents', what='parents',
               cat_head='Workplace', cats=['In an office', 'In a factory', 'In a shop or market', 'In a hospital', 'In a school', 'On a farm'],
               series=[('Parents', [12, 9, 8, 5, 4, 2])], max=14, step=2),
    outline=O(['The bar chart shows …', 'where the 40 parents of … work'],
              ['Overall, … is the most common workplace', '… is the least common'],
              'Give the numbers for the three biggest workplaces. Use the present simple: <b>work</b>.', ['Twelve parents work in an office.', 'nine parents work in …', 'in a shop or a market'],
              'Give the numbers for the other workplaces. Use one negative sentence (<b>do not</b>).', ['… parents work in a hospital', 'Only two parents work on a farm.', '… do not work on farms']),
    model=['The bar chart shows where the 40 parents of 20 students in Class 9A work.',
           'Overall, an office is the most common workplace for these parents, and a farm is the least common.',
           'Twelve parents work in an office, and nine parents work in a factory. Eight parents work in a shop or a market.',
           'Five parents work in a hospital, and four parents work in a school. Only two parents work on a farm, so thirty-eight of the parents do not work on farms.'],
    secs=900, mn=80, mx=100, extra=[38])

W1[7] = dict(
    sub='Task 1 · What time do they get up? (80–100 words)', h='Task 1 · Weekdays and the weekend',
    task=task_text('The bar chart below shows what time 30 students get up on weekdays and at the weekend.'),
    chart=dict(kind='bar', title='What time 30 students get up on weekdays and at the weekend', unit='Number of students', what='students',
               cat_head='Time', cats=['Before 6:00', '6:00–6:30', '6:30–7:00', 'After 7:00'],
               series=[('On weekdays', [6, 15, 7, 2]), ('At the weekend', [1, 4, 10, 15])], max=16, step=4),
    outline=O(['The bar chart shows what time … get up', 'on weekdays and at the weekend'],
              ['Overall, most students get up early on weekdays', 'but they usually get up late at the weekend'],
              'Weekdays: give the biggest and the smallest numbers. Use <b>at</b> + time, <b>before / after</b>.', ['On weekdays, fifteen students get up between … and …', 'before six o’clock', 'Only two students …'],
              'Weekend: give the numbers and show the difference.', ['At the weekend, it is very different.', 'Half of the students get up after …', 'Only one student gets up …'],
              d1_head='Details 1<br>Weekdays', d2_head='Details 2<br>Weekend'),
    model=['The bar chart shows what time 30 students get up on weekdays and at the weekend.',
           'Overall, most students get up early on weekdays, but they usually get up late at the weekend.',
           'On weekdays, fifteen students get up between six and half past six, and six students get up before six o’clock. Only two students get up after seven.',
           'At the weekend, it is very different. Half of the students get up after seven o’clock, and ten get up between half past six and seven. Only one student gets up before six.'],
    secs=900, mn=80, mx=100, extra=[6, 7], halves=True)

W1[8] = dict(
    sub='Task 1 · Breakfast in Class 7A (80–100 words)', h='Task 1 · What do they have for breakfast?',
    task=task_text('The bar chart below shows what the 30 students in Class 7A usually have for breakfast on school days.'),
    chart=dict(kind='bar', title='Breakfast of the 30 students in Class 7A on school days', unit='Number of students', what='students',
               cat_head='Breakfast', cats=['Bread', 'Rice', 'Noodles', 'Cereal and milk', 'Nothing'],
               series=[('Students', [9, 8, 6, 3, 4])], max=10, step=2),
    outline=O(['The bar chart shows what … usually have for breakfast'],
              ['Overall, … are the most popular breakfast foods', 'but some students do not have any breakfast'],
              'Give the numbers for the top three foods. Use <b>some</b> with bread and rice.', ['Nine students have some bread …', 'eight students have some rice', 'Together, that is …'],
              'Give the other numbers. Use <b>any</b> in the negative sentence.', ['Only three students have some cereal and milk.', 'Four students do not have any breakfast …', 'they do not eat anything']),
    model=['The bar chart shows what the 30 students in Class 7A usually have for breakfast on school days.',
           'Overall, bread and rice are the most popular breakfast foods, but some students do not have any breakfast.',
           'Nine students have some bread in the morning, and eight students have some rice. Together, that is seventeen students. Six students have noodles.',
           'Only three students have some cereal and milk for breakfast. Four students do not have any breakfast at all, and they do not eat anything before school.'],
    secs=900, mn=80, mx=100, extra=[17])

W1[9] = dict(
    sub='Task 1 · Food that families buy in a week (80–100 words)', h='Task 1 · How much food do families buy?',
    task=task_text('The table below shows how much food one family buys in a week. The numbers come from a survey of 20 families.'),
    chart=dict(kind='table', title='Food that one family buys in a week (average of 20 families)', unit='Survey of 20 families',
               cols=['Food', 'Amount in one week'],
               rows=[['Rice', '6 kilos'], ['Milk', '5 litres'], ['Vegetables', '4 kilos'], ['Meat', '2 kilos'], ['Eggs', '15 eggs'], ['Sugar', '500 grams']]),
    outline=O(['The table shows …', 'the amount of food that …', 'The numbers come from a survey of …'],
              ['Overall, families buy a lot of …', 'but they buy only a little …'],
              'Give the amounts of the three biggest foods. Use <b>a lot of</b> + uncountable nouns.', ['Each family buys six kilos of rice …', 'five litres of milk', 'They also buy …'],
              'Give the other amounts. Use <b>many</b> with eggs and <b>not much</b> with sugar.', ['… two kilos of meat', 'fifteen eggs — not many eggs', 'They do not buy much sugar, only …'],
              intro_what='One or two sentences: what does the table show? Who answered?'),
    model=['The table shows the amount of food that one family buys in a week. The numbers come from a survey of 20 families.',
           'Overall, families buy a lot of rice, milk and vegetables, but they buy only a little sugar.',
           'Each family buys six kilos of rice and five litres of milk a week. They also buy four kilos of vegetables, so vegetables are popular too.',
           'Each family buys two kilos of meat and fifteen eggs a week, so they do not eat many eggs every day. They do not buy much sugar, only 500 grams.'],
    secs=900, mn=80, mx=100)

W1[10] = dict(
    sub='Task 1 · Food for a class dinner (80–100 words)', h='Task 1 · What would they like to eat?',
    task=task_text('The bar chart below shows what the 30 students in Class 8B would like to eat at a restaurant for their end-of-year dinner.'),
    chart=dict(kind='bar', title='What the 30 students in Class 8B would like to eat at their end-of-year dinner', unit='Number of students',
               what='students', cat_head='Food', cats=['Pizza', 'Fried chicken', 'Sandwiches', 'Noodle soup', 'Salad'],
               series=[('Students', [10, 8, 6, 4, 2])], max=12, step=2),
    outline=O(['The bar chart shows what … would like to eat'],
              ['Overall, … is the most popular choice', '… is the least popular'],
              'Give the numbers for the top two foods. Use <b>would like</b>.', ['Ten students would like pizza.', 'Together, that is eighteen students', 'more than half of the class'],
              'Give the numbers for the other foods. Use <b>of them</b>.', ['Six students would like sandwiches.', 'Only two of them would like salad.']),
    model=['The bar chart shows what the 30 students in Class 8B would like to eat at a restaurant for their end-of-year dinner.',
           'Overall, pizza is the most popular choice, and salad is the least popular.',
           'Ten students would like pizza, and eight students would like fried chicken. Together, that is eighteen students, so more than half of the class would like one of these two foods.',
           'Six students would like sandwiches, and four students would like noodle soup. Only two of them would like salad.'],
    secs=900, mn=80, mx=100, extra=[18], halves=True)

W1[11] = dict(
    sub='Task 1 · Where we buy clothes and books (80–100 words)', h='Task 1 · Where do they buy clothes and books?',
    task=task_text('The bar chart below shows where 30 students usually buy their clothes and their books.'),
    chart=dict(kind='bar', title='Where 30 students usually buy clothes and books', unit='Number of students', what='students',
               cat_head='Place', cats=['Online', 'Shopping centre', 'Market', 'Small shops'],
               series=[('Clothes', [13, 9, 6, 2]), ('Books', [8, 4, 2, 16])], max=16, step=4),
    outline=O(['The bar chart shows where … buy …'],
              ['Overall, … is the most popular way to buy clothes', 'but … are the most popular places to buy books'],
              'Clothes: give the numbers for all four places. Use <b>them</b> for clothes.', ['Thirteen students buy their clothes online', 'nine buy them in a shopping centre', 'only two buy them in small shops'],
              'Books: give the numbers and show the difference.', ['Books are different.', 'Sixteen students buy books in small shops', 'Only four buy books …'],
              d1_head='Details 1<br>Clothes', d2_head='Details 2<br>Books'),
    model=['The bar chart shows where 30 students usually buy their clothes and their books.',
           'Overall, online shopping is the most popular way to buy clothes, but small shops are the most popular places to buy books.',
           'Thirteen students buy their clothes online, and nine buy them in a shopping centre. Six students buy clothes at the market, and only two buy them in small shops.',
           'Books are different. Sixteen students buy books in small shops, and eight buy them online. Only four buy books in a shopping centre, and two buy them at the market.'],
    secs=900, mn=80, mx=100)

W1[12] = dict(
    sub='Task 1 · What can Class 6B do? (80–100 words)', h='Task 1 · What can they do?',
    task=task_text('The bar chart below shows how many of the 30 students in Class 6B can do five different things.'),
    chart=dict(kind='bar', title='What the 30 students in Class 6B can do', unit='Number of students who can do each thing (one student can do more than one thing)',
               what='students', cat_head='Skill', cats=['Ride a bike', 'Swim', 'Cook a meal', 'Play chess', 'Play an instrument'],
               series=[('Students', [27, 18, 12, 10, 8])], max=30, step=5),
    outline=O(['The bar chart shows how many of … can …'],
              ['Overall, most students can …', 'but only a small number can …'],
              'Give the numbers for the top three skills. Use <b>can</b> and one <b>cannot</b>.', ['Twenty-seven students can ride a bike', 'so only three students cannot …', 'Eighteen students can swim'],
              'Give the numbers for the other skills.', ['Ten students can play chess', 'only eight can play …', 'This means that … cannot …']),
    model=['The bar chart shows how many of the 30 students in Class 6B can do five different things.',
           'Overall, most students can ride a bike, but only a small number can play a musical instrument.',
           'Twenty-seven students can ride a bike, so only three students cannot ride one. Eighteen students can swim, and twelve students can cook a meal.',
           'Ten students can play chess, and only eight can play a musical instrument. This means that twenty-two students cannot play an instrument.'],
    secs=900, mn=80, mx=100, extra=[3, 22])

W1[13] = dict(
    sub='Task 1 · Favourite free-time activities (80–100 words)', h='Task 1 · What do they enjoy doing?',
    task=task_text('The bar chart below shows the favourite free-time activities of the 30 students in Class 9B.'),
    chart=dict(kind='bar', title='Favourite free-time activities of the 30 students in Class 9B', unit='Number of students', what='students',
               cat_head='Activity', cats=['Playing football', 'Listening to music', 'Going shopping', 'Going cycling', 'Playing the guitar'],
               series=[('Students', [9, 7, 6, 4, 4])], max=10, step=2),
    outline=O(['The bar chart shows …', 'the favourite free-time activities of …'],
              ['Overall, … is the most popular activity', '… are the least popular'],
              'Give the numbers for the top three activities. Use <b>enjoy / like / love + V-ing</b>.', ['Nine students enjoy playing football', 'seven students like …', 'Six students love going shopping'],
              'Give the numbers for the last two activities. They are the same.', ['… have the same number of students', 'Four students like …, and four students enjoy …']),
    model=['The bar chart shows the favourite free-time activities of the 30 students in Class 9B.',
           'Overall, playing football is the most popular activity, and going cycling and playing the guitar are the least popular.',
           'Nine students enjoy playing football most, and seven students like listening to music. Six students love going shopping in their free time.',
           'Going cycling and playing the guitar have the same number of students. Four students like going cycling best, and four students enjoy playing the guitar most.'],
    secs=900, mn=80, mx=100)

W1[14] = dict(
    sub='Task 1 · Monday morning and Friday afternoon (80–100 words)', h='Task 1 · How do they feel?',
    task=task_text('The bar chart below shows how 30 students feel on Monday morning and on Friday afternoon.'),
    chart=dict(kind='bar', title='How 30 students feel on Monday morning and on Friday afternoon', unit='Number of students', what='students',
               cat_head='Feeling', cats=['Tired', 'Bored', 'Happy', 'Excited'],
               series=[('Monday morning', [13, 9, 5, 3]), ('Friday afternoon', [5, 3, 12, 10])], max=14, step=2),
    outline=O(['The bar chart shows how … feel', 'at two times of the week'],
              ['Overall, many students feel … on Monday morning', 'but most of them feel … on Friday afternoon'],
              'Monday morning: give the numbers. Use <b>too</b> in a positive sentence.', ['On Monday morning, thirteen students feel tired', 'nine students feel bored too', 'Only five students feel happy'],
              'Friday afternoon: give the numbers. Use <b>either</b> in a negative sentence.', ['On Friday afternoon, twelve students feel happy', 'Only five students feel tired', 'not many students feel bored either'],
              d1_head='Details 1<br>Monday', d2_head='Details 2<br>Friday'),
    model=['The bar chart shows how 30 students feel at two times of the week: on Monday morning and on Friday afternoon.',
           'Overall, many students feel tired on Monday morning, but most of them feel happy or excited on Friday afternoon.',
           'On Monday morning, thirteen students feel tired, and nine students feel bored too. Only five students feel happy, and three feel excited.',
           'On Friday afternoon, twelve students feel happy and ten feel excited. Only five students feel tired, and not many students feel bored either: just three.'],
    secs=900, mn=80, mx=100)

W1[15] = dict(
    sub='Task 1 · What are people doing in the park? (80–100 words)', h='Task 1 · In City Park right now',
    task=task_text('The bar chart below shows what 80 people in City Park are doing at 9 a.m. on a Sunday. Students in Class 7A counted them.'),
    chart=dict(kind='bar', title='What 80 people in City Park are doing at 9 a.m. on a Sunday', unit='Number of people (counted by Class 7A)',
               what='people', cat_head='Activity', cats=['Walking', 'Running', 'Doing exercise', 'Sitting and talking', 'Reading'],
               series=[('People', [28, 18, 15, 12, 7])], max=30, step=5),
    outline=O(['The bar chart shows what … are doing …'],
              ['Overall, most of the people are …', '… is the most popular activity'],
              'Give the numbers for the top three activities. Use the present continuous: <b>are + V-ing</b>.', ['Twenty-eight people are walking', 'eighteen people are running', 'Fifteen people are doing exercise'],
              'Give the numbers for the other activities.', ['Twelve people are sitting and talking', 'only seven people are reading', 'the least popular activity']),
    model=['The bar chart shows what 80 people in City Park are doing at nine o’clock on a Sunday morning. Students in Class 7A counted the people.',
           'Overall, most of the people are doing some kind of exercise, and walking is the most popular activity in the park.',
           'Twenty-eight people are walking in the park, and eighteen people are running. Fifteen people are doing exercise.',
           'Twelve people are sitting and talking, and only seven people are reading, so reading is the least popular activity at this time.'],
    secs=900, mn=80, mx=100, extra=[9])

W1[16] = dict(
    sub='Task 1 · Usually and today (80–100 words)', h='Task 1 · How are they travelling today?',
    task=task_text('The bar chart below shows how 30 students usually travel to school, and how they are travelling today. Today it is raining.'),
    chart=dict(kind='bar', title='How 30 students usually travel to school, and how they are travelling today (a rainy day)', unit='Number of students',
               what='students', cat_head='Transport', cats=['By bike', 'By motorbike', 'By bus', 'By car', 'On foot'],
               series=[('Usually', [12, 8, 4, 1, 5]), ('Today (rainy day)', [4, 11, 8, 5, 2])], max=12, step=2),
    outline=O(['The bar chart shows how … usually travel', 'and how they are travelling today'],
              ['Overall, the bike is usually the most popular way', 'but today the motorbike is …'],
              'Bike and walking: compare <b>usually</b> (present simple) with <b>today</b> (present continuous).', ['Usually, twelve students cycle to school', 'but today only four students are cycling', 'Five students usually walk'],
              'Motorbike, bus and car: compare again.', ['In contrast, eleven students are going by motorbike today', 'Usually, only eight …', 'Today five students are coming by car.'],
              d1_head='Details 1<br>Bike &amp; foot', d2_head='Details 2<br>Motorbike, bus, car'),
    model=['The bar chart shows how 30 students usually travel to school and how they are travelling today, on a rainy day.',
           'Overall, the bike is usually the most popular way to travel, but today the motorbike is the most popular.',
           'Usually, twelve students cycle to school, but today only four students are cycling. Five students usually walk, but today only two are walking.',
           'In contrast, eleven students are going by motorbike today, and eight are taking the bus. Usually, only eight go by motorbike and four take the bus. Today five students are coming by car.'],
    secs=900, mn=80, mx=100)

W1[17] = dict(
    sub='Task 1 · Weekend places in town (80–100 words)', h='Task 1 · Where do they go at the weekend?',
    task=task_text('The bar chart below shows the places in town where 30 students like to go at the weekend.'),
    chart=dict(kind='bar', title='Places in town where 30 students like to go at the weekend', unit='Number of students', what='students',
               cat_head='Place', cats=['The park', 'The shopping centre', 'The cinema', 'The library', 'The swimming pool'],
               series=[('Students', [11, 9, 5, 3, 2])], max=12, step=2),
    outline=O(['The bar chart shows the places in town where …'],
              ['Overall, the … is the most popular place', 'the … is the least popular'],
              'Give the numbers for the two top places. Use <b>go to the …</b>.', ['Eleven students like going to the park', 'nine students like going to the …', 'two thirds of the class'],
              'Give the numbers for the other places.', ['Five students like going to the cinema', 'Only two students like going to the …']),
    model=['The bar chart shows the places in town where 30 students like to go at the weekend.',
           'Overall, the park is the most popular place, and the swimming pool is the least popular.',
           'Eleven students like going to the park, and nine students like going to the shopping centre. Together, that is twenty students, or two thirds of the class.',
           'Five students like going to the cinema, and three like going to the library. Only two students like going to the swimming pool at the weekend.'],
    secs=900, mn=80, mx=100, extra=[20])

# ---------------- Review L01–L14 (3 topics) ----------------
REVIEW = {}
REVIEW['A'] = dict(
    h='Task 1 · Favourite colours for clothes',
    task=task_text('The bar chart below shows the favourite colours for clothes of 15 boys and 15 girls in Class 7C.'),
    chart=dict(kind='bar', title='Favourite colours for clothes of 15 boys and 15 girls in Class 7C', unit='Number of students', what='students',
               cat_head='Colour', cats=['Black', 'Blue', 'White', 'Pink', 'Red'],
               series=[('Boys', [6, 5, 2, 0, 2]), ('Girls', [3, 3, 2, 5, 2])], max=8, step=2),
    outline=[('Mở bài', 'Diễn đạt lại đề: biểu đồ cho biết gì, về ai (The bar chart shows …).'),
             ('Tổng quan', '<b>Overall, …</b> màu phổ biến nhất của nam và của nữ. Không ghi số.'),
             ('Chi tiết 1 · nam', 'Số liệu của các bạn nam (Six boys like … best). Có một màu không ai chọn (no boys …).'),
             ('Chi tiết 2 · nữ', 'Số liệu của các bạn nữ; hai màu có cùng số người (the same number of …).')],
    model=['The bar chart shows the favourite colours for clothes of the 15 boys and 15 girls in Class 7C.',
           'Overall, black is the most popular colour for boys, and pink is the most popular colour for girls.',
           'Six boys like black clothes best, and five boys like blue. Two boys like white, two boys like red, and no boys choose pink.',
           'For the girls, five like pink best. Three girls like black, and three like blue. White and red have the same number of girls: two each.'],
    mn=80, mx=100)

REVIEW['B'] = dict(
    h='Task 1 · Drinks at a café in three classes',
    task=task_text('The table below shows which drinks the students in three classes would like to have at a café.'),
    chart=dict(kind='table', title='Drinks that students would like to have at a café', unit='Number of students (30 in each class)',
               cols=['Drink', 'Class 6A', 'Class 7A', 'Class 8A'],
               rows=[['Milk tea', 12, 10, 14], ['Fruit juice', 9, 8, 5], ['Smoothie', 6, 7, 4], ['Water', 3, 5, 7]]),
    outline=[('Mở bài', 'Diễn đạt lại đề: bảng cho biết gì, ba lớp, mỗi lớp 30 học sinh (The table shows …).'),
             ('Tổng quan', '<b>Overall, …</b> đồ uống được chọn nhiều nhất ở cả ba lớp. Không ghi số.'),
             ('Chi tiết 1', 'Trà sữa ở ba lớp; nước ép là lựa chọn thứ hai ở lớp nào (would like …).'),
             ('Chi tiết 2', 'Sinh tố và nước lọc: lớp nào chọn nhiều, lớp nào chọn ít.')],
    model=['The table shows which drinks the students in three classes would like to have at a café. There are 30 students in each class.',
           'Overall, milk tea is the most popular drink in all three classes.',
           'Twelve students in Class 6A, ten in Class 7A and fourteen in Class 8A would like milk tea. Fruit juice is the second choice in Class 6A and Class 7A, with nine and eight students.',
           'Seven students in Class 7A would like a smoothie. Water is the least popular drink in Class 6A, but in Class 8A, seven students would like water.'],
    mn=80, mx=100)

REVIEW['C'] = dict(
    h='Task 1 · Favourite school subjects',
    task=task_text('The bar chart below shows the favourite school subjects of the 30 students in Class 8B.'),
    chart=dict(kind='bar', title='Favourite school subjects of the 30 students in Class 8B', unit='Number of students', what='students',
               cat_head='Subject', cats=['English', 'Maths', 'PE', 'Art', 'History'], series=[('Students', [9, 7, 6, 5, 3])], max=10, step=2),
    outline=[('Mở bài', 'Diễn đạt lại đề: biểu đồ cho biết gì, về ai (The bar chart shows …).'),
             ('Tổng quan', '<b>Overall, …</b> môn được yêu thích nhất và ít nhất. Không ghi số.'),
             ('Chi tiết 1', 'Hai môn đứng đầu + cộng lại (Together, … more than half of the class).'),
             ('Chi tiết 2', 'Các môn còn lại (… students like … best; Only three students …).')],
    model=['The bar chart shows the favourite school subjects of the 30 students in Class 8B. Each student can choose one subject.',
           'Overall, English is the most popular subject in the class, and History is the least popular one.',
           'Nine students like English best, and seven students like Maths best. Together, these two subjects are the favourites of sixteen students, more than half of the class.',
           'Six students like PE best, and five students like Art best. Only three students say that History is their favourite subject.'],
    mn=80, mx=100, extra=[16], halves=True)

# ---------------- Writing & Speaking Test L01–L14 (lessons/Writing_Speaking_Test_L01-L14.html) ----------------
# A test page: the students see the task and the chart only. 'model' is for the teacher (marking), not shown on the page.
TEST = dict(
    intro='The bar chart below shows the main free-time activity of 30 students on weekdays and at the weekend.',
    chart=dict(kind='bar', title='Main free-time activity of 30 students on weekdays and at the weekend', unit='Number of students', what='students',
               cat_head='Activity', cats=['Watching TV or videos', 'Playing sport', 'Meeting friends', 'Reading', 'Helping at home'],
               series=[('On weekdays', [11, 5, 3, 6, 5]), ('At the weekend', [6, 9, 8, 3, 4])], max=12, step=2),
    model=['The bar chart shows the main free-time activity of 30 students on weekdays and at the weekend.',
           'Overall, watching TV or videos is the most popular activity on weekdays, but at the weekend playing sport is the most popular.',
           'On weekdays, eleven students watch TV or videos, and six students read. Five students play sport, five help at home, and only three meet their friends.',
           'At the weekend, nine students play sport and eight meet their friends. Only six students watch TV or videos, four help at home, and just three read.'],
    mn=80, mx=100)
