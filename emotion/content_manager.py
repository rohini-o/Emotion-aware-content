"""
Content Manager
Manages quizzes, videos, and messages based on detected emotion
"""

import json
import os
import random

class ContentManager:
    """Manages adaptive content based on emotions"""
    
    def __init__(self):
        # HARDCODED DATABASE FOR RELIABILITY
        self.quizzes = {
            'python_basics': {
                'easy': [
                    {'q': 'What is the correct file extension for Python files?', 'o': ['.py', '.python', '.pt', '.txt'], 'a': 0, 'h': 'It is short for Python.', 'e': 'Python files always end with .py'},
                    {'q': 'Which function outputs text to the screen?', 'o': ['print()', 'echo()', 'write()', 'log()'], 'a': 0, 'h': 'It "prints" to the console.', 'e': 'print() is the standard output function.'},
                    {'q': 'How do you create a variable?', 'o': ['x = 5', 'var x = 5', 'int x = 5', 'variable x = 5'], 'a': 0, 'h': 'Python is dynamically typed.', 'e': 'Just assign a value: name = value'},
                    {'q': 'Which symbol is used for comments?', 'o': ['#', '//', '/* */', '--'], 'a': 0, 'h': 'Used for hashtags too.', 'e': '# starts a single-line comment.'},
                    {'q': 'Is Python case-sensitive?', 'o': ['Yes', 'No', 'Sometimes', 'Only strings'], 'a': 0, 'h': 'Is "Age" the same as "age"?', 'e': 'Yes, variable "A" is different from "a".'},
                    {'q': 'What does int(3.8) return?', 'o': ['3', '3.8', '4', 'Error'], 'a': 0, 'h': 'It truncates the decimal.', 'e': 'int() cuts off the decimal part.'},
                    {'q': 'Which keyword starts a function?', 'o': ['def', 'func', 'function', 'define'], 'a': 0, 'h': 'Short for define.', 'e': 'Functions start with "def".'},
                    {'q': 'List index starts at?', 'o': ['0', '1', '-1', 'Any'], 'a': 0, 'h': 'Programmers count from...', 'e': 'Python lists are 0-indexed.'},
                    {'q': 'What is the correct way to make a list?', 'o': ['[1, 2]', '(1, 2)', '{1, 2}', '<1, 2>'], 'a': 0, 'h': 'Square brackets.', 'e': 'Lists use [].'},
                    {'q': 'How do you check length of a list?', 'o': ['len()', 'size()', 'length()', 'count()'], 'a': 0, 'h': 'Short for length.', 'e': 'len(list) is the way.'}
                ],
                'medium': [
                    {'q': 'What is the output of 3 * "A"?', 'o': ['AAA', '3A', 'Error', 'A3'], 'a': 0, 'h': 'String replication.', 'e': 'Strings can be multiplied to repeat them.'},
                    {'q': 'Which is immutable?', 'o': ['Tuple', 'List', 'Dictionary', 'Set'], 'a': 0, 'h': 'You cannot change its items.', 'e': 'Tuples () are immutable.'},
                    {'q': 'How do you add an item to a list?', 'o': ['append()', 'add()', 'push()', 'insert_end()'], 'a': 0, 'h': 'Append to the end.', 'e': 'my_list.append(item) adds to the end.'},
                    {'q': 'What is the result of 10 // 3?', 'o': ['3', '3.33', '4', '1'], 'a': 0, 'h': 'Floor division.', 'e': '// drops the decimal part.'},
                    {'q': 'Which keyword defines a loop with a condition?', 'o': ['while', 'for', 'repeat', 'loop'], 'a': 0, 'h': 'While something is true...', 'e': 'while loops run as long as condition is true.'},
                    {'q': 'How do you handle errors in Python?', 'o': ['try/except', 'catch/throw', 'error/handle', 'if/else'], 'a': 0, 'h': 'Standard blocks.', 'e': 'try: ... except: ... handles errors.'}
                ],
                'hard': [
                    {'q': 'What is __init__?', 'o': ['Constructor', 'Destructor', 'Importer', 'Decorator'], 'a': 0, 'h': 'Runs when object is created.', 'e': 'It initializes the object.'},
                    {'q': 'What is a decorator?', 'o': ['Modifies function behavior', 'A type of variable', 'A UI element', 'A comment'], 'a': 0, 'h': 'Uses @ symbol.', 'e': 'Decorators wrap functions to modify behavior.'},
                    {'q': 'What is the purpose of "self" in a class?', 'o': ['Reference to instance', 'Global variable', 'Static method', 'Local variable'], 'a': 0, 'h': 'Refers to the object itself.', 'e': 'self links methods to instance data.'}
                ]
            },
            'movies': {
                'english': {
                    'easy': [
                        {'q': 'Who directed "Inception"?', 'o': ['Christopher Nolan', 'Steven Spielberg', 'James Cameron', 'Quentin Tarantino'], 'a': 0, 'h': 'He also did the Dark Knight trilogy.', 'e': 'Nolan is famous for complex plots.'},
                        {'q': 'What is the highest-grossing film of all time?', 'o': ['Avatar', 'Avengers: Endgame', 'Titanic', 'Star Wars'], 'a': 0, 'h': 'Blue people.', 'e': 'Avatar holds the record with over $2.9 billion.'},
                        {'q': 'Who played Iron Man in the MCU?', 'o': ['Robert Downey Jr.', 'Chris Evans', 'Chris Hemsworth', 'Mark Ruffalo'], 'a': 0, 'h': 'RDJ.', 'e': 'Robert Downey Jr. started the MCU in 2008.'},
                        {'q': 'Which franchise features a boy wizard?', 'o': ['Harry Potter', 'Lord of the Rings', 'Star Wars', 'Narnia'], 'a': 0, 'h': 'The boy who lived.', 'e': 'Harry Potter is by J.K. Rowling.'}
                    ],
                    'medium': [
                        {'q': 'In "The Matrix", Neo takes which pill?', 'o': ['Red', 'Blue', 'Green', 'Yellow'], 'a': 0, 'h': 'Red reveals truth.', 'e': 'He chose the red pill.'},
                        {'q': 'Who directed "Pulp Fiction"?', 'o': ['Quentin Tarantino', 'Martin Scorsese', 'Wes Anderson', 'David Fincher'], 'a': 0, 'h': 'Dialogue master.', 'e': 'Tarantino won an Oscar for this.'},
                        {'q': 'Which movie features the line "I\'ll be back"?', 'o': ['The Terminator', 'Predator', 'Total Recall', 'Commando'], 'a': 0, 'h': 'Schwarzenegger classic.', 'e': 'Terminator is his most famous role.'}
                    ],
                    'hard': [
                        {'q': 'Which film won the first Academy Award for Best Picture?', 'o': ['Wings', 'Sunrise', '7th Heaven', 'The Racket'], 'a': 0, 'h': 'Silent movie about pilots.', 'e': 'Wings (1927) was the first winner.'},
                        {'q': 'Which actor has won the most Oscars for Best Actor?', 'o': ['Daniel Day-Lewis', 'Jack Nicholson', 'Tom Hanks', 'Marlon Brando'], 'a': 0, 'h': 'He won 3 times.', 'e': 'Day-Lewis is a legend for Method Acting.'}
                    ]
                },
                'hindi': {
                    'easy': [
                        {'q': 'Who directed "Lagaan"?', 'o': ['Ashutosh Gowariker', 'Sanjay Leela Bhansali', 'Karan Johar', 'Rajkumar Hirani'], 'a': 0, 'h': 'He also directed Jodhaa Akbar.', 'e': 'Ashutosh directed this Oscar-nominated film.'},
                        {'q': 'Which actor is the "Shahenshah" of Bollywood?', 'o': ['Amitabh Bachchan', 'Shah Rukh Khan', 'Salman Khan', 'Aamir Khan'], 'a': 0, 'h': 'Big B.', 'e': 'Amitabh Bachchan is the Shahenshah.'},
                        {'q': 'Who played "Geet" in Jab We Met?', 'o': ['Kareena Kapoor', 'Priyanka Chopra', 'Deepika Padukone', 'Alia Bhatt'], 'a': 0, 'h': 'Main apni favorite hoon.', 'e': 'Kareena\'s iconic role.'}
                    ],
                    'medium': [
                        {'q': 'In which year was DDLJ released?', 'o': ['1995', '1992', '1998', '2000'], 'a': 0, 'h': 'Mid-90s classic.', 'e': '1995 was the year.'},
                        {'q': 'Who composed the music for "Rockstar"?', 'o': ['A.R. Rahman', 'Pritam', 'Vishal-Shekhar', 'Amit Trivedi'], 'a': 0, 'h': 'Mozart of Madras.', 'e': 'A.R. Rahman gave a masterpiece.'},
                        {'q': 'Which movie is about a deaf-mute girl and a simple man?', 'o': ['Bajrangi Bhaijaan', 'Sultan', 'PK', 'Ghajini'], 'a': 0, 'h': 'Salman Khan as Pawan.', 'e': 'Bajrangi Bhaijaan was a huge hit.'}
                    ],
                    'hard': [
                        {'q': 'Who was the first Indian to win an Oscar?', 'o': ['Bhanu Athaiya', 'Satyajit Ray', 'A.R. Rahman', 'Resul Pookutty'], 'a': 0, 'h': 'Costume designer for Gandhi.', 'e': 'Bhanu Athaiya won in 1982.'},
                        {'q': 'Who directed the classic "Mughal-e-Azam"?', 'o': ['K. Asif', 'Mehboob Khan', 'Raj Kapoor', 'Guru Dutt'], 'a': 0, 'h': 'Took 10 years to make.', 'e': 'K. Asif made the greatest epic.'}
                    ]
                },
                'telugu': {
                    'easy': [
                        {'q': 'Who directed the "Baahubali" series?', 'o': ['S.S. Rajamouli', 'Sukumar', 'Trivikram Srinivas', 'Koratala Siva'], 'a': 0, 'h': 'RRR director.', 'e': 'Rajamouli is the visionary.'},
                        {'q': 'Which film won the Oscar for Naatu Naatu?', 'o': ['RRR', 'Pushpa', 'Baahubali 2', 'Eega'], 'a': 0, 'h': 'Ram Charan and Jr NTR.', 'e': 'RRR won in 2023.'},
                        {'q': 'Who is the "Rebel Star"?', 'o': ['Prabhas', 'Mahesh Babu', 'Pawan Kalyan', 'Allu Arjun'], 'a': 0, 'h': 'Baahubali himself.', 'e': 'Prabhas is the Rebel Star.'}
                    ],
                    'medium': [
                        {'q': 'Who is known as the "Mega Star" of Tollywood?', 'o': ['Chiranjeevi', 'Nagarjuna', 'Balakrishna', 'Venkatesh'], 'a': 0, 'h': 'Father of Ram Charan.', 'e': 'Chiranjeevi is the legend.'},
                        {'q': 'Which movie features a man as a fly?', 'o': ['Eega', 'Magadheera', 'Maryada Ramanna', 'Yamadonga'], 'a': 0, 'h': 'Directed by Rajamouli.', 'e': 'Eega was a creative masterpiece.'},
                        {'q': 'What is Mahesh Babu\'s nickname?', 'o': ['Prince', 'King', 'Boss', 'Style'], 'a': 0, 'h': 'Royal title.', 'e': 'He is called Prince.'}
                    ],
                    'hard': [
                        {'q': 'First Telugu sound film "Bhakta Prahlada"?', 'o': ['1932', '1931', '1935', '1940'], 'a': 1, 'h': 'Early 30s.', 'e': '1931 was the release year.'},
                        {'q': 'Who was the first Telugu actor to win Padma Vibhushan?', 'o': ['Akkineni Nageswara Rao', 'NTR', 'Chiranjeevi', 'SV Ranga Rao'], 'a': 0, 'h': 'ANR.', 'e': 'ANR was the first.'}
                    ]
                }
            },
            'arts': {
                'easy': [
                    {'q': 'Who painted the "Mona Lisa"?', 'o': ['Leonardo da Vinci', 'Pablo Picasso', 'Vincent van Gogh', 'Claude Monet'], 'a': 0, 'h': 'A Renaissance polymath.', 'e': 'Leonardo da Vinci painted it in the early 16th century.'},
                    {'q': 'Which artist cut off his own ear?', 'o': ['Vincent van Gogh', 'Salvador Dali', 'Andy Warhol', 'Frida Kahlo'], 'a': 0, 'h': 'Starry Night creator.', 'e': 'Van Gogh is known for this tragic incident.'},
                    {'q': 'What are the three primary colors?', 'o': ['Red, Blue, Yellow', 'Red, Green, Blue', 'Orange, Green, Purple', 'Black, White, Grey'], 'a': 0, 'h': 'Basic colors used to mix others.', 'e': 'Red, Blue, and Yellow are primary.'}
                ],
                'medium': [
                    {'q': 'What art movement is Salvador Dali associated with?', 'o': ['Surrealism', 'Cubism', 'Impressionism', 'Pop Art'], 'a': 0, 'h': 'Melting clocks.', 'e': 'Dali was a leader in Surrealism.'},
                    {'q': 'Who painted "The Starry Night"?', 'o': ['Vincent van Gogh', 'Claude Monet', 'Edvard Munch', 'Gustav Klimt'], 'a': 0, 'h': 'Post-Impressionist master.', 'e': 'Van Gogh painted it in 1889.'},
                    {'q': 'What is the "Golden Ratio" used for?', 'o': ['Composition', 'Mixing colors', 'Cleaning brushes', 'Measuring canvas'], 'a': 0, 'h': 'Mathematical beauty.', 'e': 'It helps create visually pleasing layouts.'}
                ],
                'hard': [
                    {'q': 'What is "Chiaroscuro"?', 'o': ['Light-dark contrast', 'A type of paint', 'A sculpture tool', 'Art school'], 'a': 0, 'h': 'Think of shadow.', 'e': 'It is the use of strong contrasts between light and dark.'},
                    {'q': 'Who sculpted "David"?', 'o': ['Michelangelo', 'Donatello', 'Bernini', 'Rodin'], 'a': 0, 'h': 'Renaissance giant.', 'e': "Michelangelo's David is a masterpiece."}
                ]
            },
            'motivation': {
                'easy': [
                    {'q': 'Which tech entrepreneur founded SpaceX?', 'o': ['Elon Musk', 'Jeff Bezos', 'Bill Gates', 'Steve Jobs'], 'a': 0, 'h': 'Mars mission goal.', 'e': 'Elon Musk founded SpaceX in 2002.'},
                    {'q': 'What does "Growth Mindset" mean?', 'o': ['Learning from failure', 'Always being right', 'Natural talent only', 'Avoiding challenges'], 'a': 0, 'h': 'Coined by Carol Dweck.', 'e': 'It means believing abilities can be developed.'},
                    {'q': 'Who said "Stay Hungry, Stay Foolish"?', 'o': ['Steve Jobs', 'Bill Gates', 'Mark Zuckerberg', 'Jeff Bezos'], 'a': 0, 'h': 'Stanford speech.', 'e': 'Steve Jobs said it in 2005.'}
                ],
                'medium': [
                    {'q': 'Who wrote "Atomic Habits"?', 'o': ['James Clear', 'Simon Sinek', 'Tony Robbins', 'Tim Ferriss'], 'a': 0, 'h': 'Tiny changes, huge results.', 'e': 'James Clear is the author of this bestseller.'},
                    {'q': 'Simon Sinek says we should start with...?', 'o': ['Why', 'How', 'What', 'When'], 'a': 0, 'h': 'Golden Circle theory.', 'e': 'Starting with "Why" inspires action.'},
                    {'q': 'What is the "5 Second Rule" for action?', 'o': ['Count 5-4-3-2-1 and move', 'Wait 5 minutes', 'Ask 5 people', 'Do 5 things at once'], 'a': 0, 'h': 'Mel Robbins technique.', 'e': 'Counting backwards prevents overthinking.'}
                ],
                'hard': [
                    {'q': 'What is the "Pomodoro Technique"?', 'o': ['Time management', 'A cooking style', 'Yoga pose', 'Memory hack'], 'a': 0, 'h': 'Named after a tomato timer.', 'e': 'It uses 25-minute focus blocks followed by 5-minute breaks.'},
                    {'q': 'Who wrote "Man\'s Search for Meaning"?', 'o': ['Viktor Frankl', 'Jordan Peterson', 'Marcus Aurelius', 'Seneca'], 'a': 0, 'h': 'Holocaust survivor.', 'e': 'Viktor Frankl founded logotherapy.'}
                ]
            }
        }
        
        self.videos = {
            'tech': [
                {'title': 'Python within 100 Seconds', 'url': 'https://www.youtube.com/embed/x7X9w_GIm1s', 'description': 'Quick overview by Fireship.', 'duration': '1:40'},
                {'title': '5 Python Projects for Beginners', 'url': 'https://www.youtube.com/embed/8ext9G7xspg', 'description': 'Build real apps!', 'duration': '10:00'},
                {'title': 'How to Think Like a Programmer', 'url': 'https://www.youtube.com/embed/azcrPFhaY9k', 'description': 'Problem solving skills.', 'duration': '16:00'},
                {'title': 'Python Full Course', 'url': 'https://www.youtube.com/embed/rfscVS0vtbw', 'description': 'Comprehensive 6-hour tutorial.', 'duration': '6:14:00'},
                {'title': 'Web Development in 2024', 'url': 'https://www.youtube.com/embed/ER9SspLe4Hg', 'description': 'What to learn.', 'duration': '18:00'},
                {'title': 'AI vs Human Developer', 'url': 'https://www.youtube.com/embed/SnyGjS0_0Ok', 'description': 'The future of coding.', 'duration': '14:00'}
            ],
            'movies': {
                'english': [
                    {'title': 'The General (Full Movie)', 'url': 'https://www.youtube.com/embed/nSAnN7R_KAc', 'description': 'Buster Keaton comedy masterpiece.', 'duration': '1:18:00'},
                    {'title': 'Night of the Living Dead', 'url': 'https://www.youtube.com/embed/7Vp-nnd3X0k', 'description': 'Horror classic (FilmRise).', 'duration': '1:36:00'}
                ],
                'hindi': [
                    {'title': 'The Legend of Bhagat Singh', 'url': 'https://www.youtube.com/embed/1_iP0B62n1A', 'description': 'Ajay Devgn masterpiece (Shemaroo).', 'duration': '2:35:00'},
                    {'title': 'Vivah (Official Full Movie)', 'url': 'https://www.youtube.com/embed/K7tN_k0B35U', 'description': 'Rajshri blockbuster (Verified Safe).', 'duration': '2:40:00'}
                ],
                'telugu': [
                    {'title': 'Suraapanam (Official Full Movie)', 'url': 'https://www.youtube.com/embed/O8u_4_M_p_c', 'description': '2024 Telugu Mystery (Volga Video).', 'duration': '2:15:00'},
                    {'title': 'Mande Suryudu (Official Movie)', 'url': 'https://www.youtube.com/embed/njsvS091n7Q', 'description': '2024 Action (FilmNagar).', 'duration': '2:30:00'}
                ]
            },
            'arts': [
                {'title': 'Louvre Museum Tour (Official)', 'url': 'https://www.youtube.com/embed/aYV9pY1pG-I', 'description': 'Walk through the worlds largest museum.', 'duration': '20:00'},
                {'title': 'The National Gallery Highlights', 'url': 'https://www.youtube.com/embed/5-T_T0_V0v0', 'description': 'Masterpieces explained.', 'duration': '15:00'},
                {'title': 'Bob Ross: The Joy of Painting', 'url': 'https://www.youtube.com/embed/oh5p5f5_-7A', 'description': 'Verified free-to-watch session.', 'duration': '30:00'}
            ],
            'motivation': [
                {'title': 'Simon Sinek: Start With Why', 'url': 'https://www.youtube.com/embed/qp0HIF3SfI4', 'description': 'TED Talk on inspiration.', 'duration': '18:00'},
                {'title': 'Tim Urban: Procrastination', 'url': 'https://www.youtube.com/embed/arj7oStGLkU', 'description': 'TED: Inside a procrastinator.', 'duration': '14:00'},
                {'title': 'Steve Jobs: 2005 Speech', 'url': 'https://www.youtube.com/embed/UF8uR6Z6KLc', 'description': 'Stay hungry, stay foolish.', 'duration': '15:00'},
                {'title': 'Make Your Bed - Admiral McRaven', 'url': 'https://www.youtube.com/embed/pxBQLFLei70', 'description': 'Discipline starts small.', 'duration': '10:00'}
            ]
        }
        
        self.music_database = {
            'tech': {
                'relax': {'title': 'Coding Focus Instrumental', 'url': 'https://www.youtube.com/embed/jfKfPfyJRdk'},
                'energetic': {'title': 'Synthwave Coding Beats', 'url': 'https://www.youtube.com/embed/9FvvbVI5rYA'},
                'surprised': {'title': 'Epic Tech Inspiration', 'url': 'https://www.youtube.com/embed/4xDzrJKXOOY'}
            },
            'movies': {
                'english': {
                    'relax': {'title': 'The Night We Met - Lord Huron', 'url': 'https://www.youtube.com/embed/wNV2D-3-WzM'},
                    'energetic': {'title': 'Interstellar - Cornfield Chase', 'url': 'https://www.youtube.com/embed/IDsCtDRV2uA'},
                    'surprised': {'title': 'Joker - Stair Dance Music', 'url': 'https://www.youtube.com/embed/zAGVQLHvwOY'}
                },
                'hindi': {
                    'relax': {'title': 'Tum Hi Ho (Official)', 'url': 'https://www.youtube.com/embed/kYtJtO4bI0Q'},
                    'energetic': {'title': 'Pasoori - Coke Studio', 'url': 'https://www.youtube.com/embed/5Eqb_-j3FDA'},
                    'surprised': {'title': 'First Class - Kalank', 'url': 'https://www.youtube.com/embed/fW4S_XGfB_o'}
                },
                'telugu': {
                    'relax': {'title': 'Samajavaragamana - ALA', 'url': 'https://www.youtube.com/embed/C_uUInu5z7U'},
                    'energetic': {'title': 'Naatu Naatu Official (RRR)', 'url': 'https://www.youtube.com/embed/OsU0CGZoV8E'},
                    'surprised': {'title': 'Ramuloo Ramulaa - ALA', 'url': 'https://www.youtube.com/embed/f_rN6G7x7rY'}
                }
            },
            'arts': {
                'relax': {'title': 'Focus Piano & Chill Beats', 'url': 'https://www.youtube.com/embed/jfKfPfyJRdk'},
                'energetic': {'title': 'Hans Zimmer: Interstellar Main Theme', 'url': 'https://www.youtube.com/embed/IDsCtDRV2uA'},
                'surprised': {'title': 'Creative Spark Instrumental', 'url': 'https://www.youtube.com/embed/5Wn4p7eK_pY'}
            },
            'motivation': {
                'relax': {'title': 'Deep Thought - Cinematic', 'url': 'https://www.youtube.com/embed/0T26_Y_9V7I'},
                'energetic': {'title': 'Unstoppable - Sia', 'url': 'https://www.youtube.com/embed/qp0HIF3SfI4'},
                'surprised': {'title': 'Hall of Fame - Script', 'url': 'https://www.youtube.com/embed/arj7oStGLkU'}
            }
        }
        
        self.messages = {
            'Happy': ["You're on fire! 🔥", "Keep crushing it!"],
            'Neutral': ["Steady progress.", "Focus moves mountains."],
            'Sad': ["It's okay to take a break. 💙", "Coding is tough, you're tougher."],
            'Frustrated': ["Breathe. Debuging is part of the process.", "One step at a time."],
            'Confused': ["Confusion is the first step to understanding.", "Let's break it down."],
            'Surprised': ["Discovery mode: ON! 🚀", "Curiosity looks good on you!"],
            'Bored': ["Let's gamify this! 🎮", "Time for a fun challenge!"]
        }

    def get_learning_strategy(self, emotion):
        strategies = {
            'Happy': "🚀 <b>Challenge Mode:</b> Try solving without looking at the hints. Speed run time!",
            'Sad': "🌱 <b>Gentle Pacing:</b> taking it slow is okay. Watch the video first, then try one easy question.",
            'Frustrated': "🧩 <b>Breakdown Method:</b> Focus on just one small concept. ignore the rest. Let's look at a worked example.",
            'Confused': "🔍 <b>Visual Mapping:</b> Draw a diagram of the variables. Watch the 'Visual Example' below.",
            'Bored': "🎮 <b>Gamification:</b> Treat this like a puzzle. Can you get 3 in a row correct?",
            'Surprised': "⚡ <b>Deep Dive:</b> Follow your curiosity! Try writing a script that breaks the rules to see what happens.",
            'Neutral': "📚 <b>Standard Flow:</b> Read the concept, review the example, then apply it in the quiz."
        }
        return strategies.get(emotion, strategies['Neutral'])

    def get_concept_lesson(self, emotion, category=None):
        cat = category.lower() if category else 'tech'
        
        # Movie-specific Lessons
        if cat == 'movies':
            lessons = {
                'simple': {
                    'title': 'Cinematic Storytelling',
                    'text': 'Movies tell stories using <b>Scenes</b> 🎬. Each scene is like a puzzle piece that fits together to make a whole story.',
                    'example_type': 'Visual Analogy',
                    'example_content': 'Scene 1: Introduction | Scene 2: Conflict | Scene 3: Resolution'
                },
                'normal': {
                    'title': 'The Rule of Thirds',
                    'text': 'In film, we divide the frame into 9 parts. Placing your actor on the grid lines creates more balance and tension than just putting them in the middle.',
                    'example_type': 'Cinematography Tip',
                    'example_content': '[ + | + | + ]\n[ + | O | + ]  <- Placing subject on intersections\n[ + | + | + ]'
                },
                'advanced': {
                    'title': 'Non-Linear Narratives',
                    'text': 'Master filmmakers like Nolan use <b>Non-Linear</b> structures. They tell the story out of order to create mystery or reflect a character\'s broken memory.',
                    'example_type': 'Script Structure',
                    'example_content': 'Beginning -> End -> Middle -> Beginning (The Loop)'
                }
            }
        elif cat == 'arts':
            lessons = {
                'simple': {'title': 'Colors & Feelings', 'text': 'Warm colors (Red/Yellow) make us feel <b>Happy</b>. Cool colors (Blue/Green) make us feel <b>Calm</b>.', 'example_type': 'Color Wheel', 'example_content': 'Red = Energy | Blue = Peace'},
                'normal': {'title': 'Perspective', 'text': 'Artists use a "vanishing point" to make 2D paper look like 3D space. Everything gets smaller as it moves away.', 'example_type': 'Visual Depth', 'example_content': 'Large House (Near) ----> Small Speck (Horizon)'},
                'advanced': {'title': 'Abstract Expressionism', 'text': 'Instead of painting objects, artists paint <b>Emotions</b> using splashes, lines, and shapes to trigger a response in the viewer.', 'example_type': 'Art Theory', 'example_content': 'Splatter = Chaos | Straight Lines = Order'}
            }
        else: # Default/Tech
            lessons = {
                'simple': {
                    'title': 'Variables (Simple View)',
                    'text': 'Think of a variable like a <b>Box</b> 📦. You write a name on the box (like <code>score</code>) and put a value inside (like <code>10</code>). Later, you can look in the box to see the value.',
                    'example_type': 'Visual Analogy',
                    'example_content': 'score = 10  →  [ Box: "score" | Content: 10 ]'
                },
                'normal': {
                    'title': 'Variables (Standard)',
                    'text': 'A variable is a named storage location in memory. In Python, you create one by assigning a value: <code>name = value</code>. You don\'t need to declare the type.',
                    'example_type': 'Code Snippet',
                    'example_content': 'score = 10\nprint(score) # Output: 10'
                },
                'advanced': {
                    'title': 'Variables (Under the Hood)',
                    'text': 'In Python, variables are <b>references</b> or pointers to objects, not boxes. <code>x = 10</code> means <code>x</code> points to an integer object <code>10</code> in memory.',
                    'example_type': 'Memory Model',
                    'example_content': 'x = [1, 2]\ny = x\ny.append(3)\n# x is now [1, 2, 3] because y points to x'
                }
            }
            
        complexity_map = {
            'Happy': 'advanced', 'Surprised': 'advanced',
            'Neutral': 'normal', 'Bored': 'normal',
            'Sad': 'simple', 'Frustrated': 'simple', 'Confused': 'simple'
        }
        level = complexity_map.get(emotion, 'normal')
        return lessons.get(level, lessons['normal'])

    def get_quiz(self, emotion, topic='python_basics', language='english'):
        try:
            diff_map = {
                'Happy': 'hard', 'Surprised': 'medium', 'Neutral': 'medium',
                'Sad': 'easy', 'Bored': 'easy', 'Confused': 'easy', 'Frustrated': 'easy'
            }
            difficulty = diff_map.get(emotion, 'medium')
            
            # Navigate nested structure for movies/others if applicable
            pool = self.quizzes.get(topic, {})
            if isinstance(pool.get('english'), dict): # Check if nested by language
                language = language.lower() if language else 'english'
                pool = pool.get(language, pool.get('english', {}))
            
            questions = pool.get(difficulty, [])
            if questions:
                # Try to get 10 questions, fallback to what's available
                count = min(len(questions), 10)
                questions_data = random.sample(questions, count)
                quizzes = []
                for q_data in questions_data:
                    quizzes.append({
                        'question': q_data['q'], 'options': q_data['o'],
                        'correct': q_data['a'], 'hint': q_data['h'],
                        'explanation': q_data['e'], 'difficulty': difficulty,
                        'topic': topic.replace('_', ' ').title()
                    })
                return quizzes
            return []
        except Exception as e:
            print(f"Quiz Error: {e}")
            return []

    def get_video(self, emotion, category=None, language='english'):
        try:
            # Override if specific category requested
            cat = category.lower() if category and category.lower() != 'all' else None
            
            if cat:
                pool = self.videos.get(cat, [])
                if isinstance(pool, dict): # Nested by language (like movies)
                    lang = language.lower() if language else 'english'
                    pool = pool.get(lang, pool.get('english', []))
                if pool: return pool

            cat_map = {
                'Happy': 'tech', 'Neutral': 'tech', 'Sad': 'motivation',
                'Frustrated': 'motivation', 'Bored': 'motivation', 'Surprised': 'tech', 'Confused': 'tech'
            }
            cat = cat_map.get(emotion, 'tech')
            return self.videos.get(cat, self.videos.get('tech', []))
        except Exception as e:
            print(f"Video Error: {e}")
            return []

    def get_music(self, emotion, category=None, language='english'):
        """Returns a mood-appropriate music track based on category and language"""
        cat = category.lower() if category else 'tech'
        if cat not in self.music_database: cat = 'tech'
        
        db = self.music_database.get(cat, {})
        if isinstance(db.get('english'), dict): # Nested by language
            lang = language.lower() if language else 'english'
            db = db.get(lang, db.get('english', {}))
        
        type_key = 'relax'
        if emotion in ['Happy', 'Energetic', 'Surprised']: type_key = 'energetic'
        if emotion in ['Bored', 'Neutral']: type_key = 'relax'
        if emotion in ['Sad', 'Frustrated', 'Confused']: type_key = 'relax'
        
        # Specific overrides
        if emotion == 'Surprised' and cat == 'arts': type_key = 'surprised'
        
        return db.get(type_key, db.get('relax'))
    
    def get_curriculum_metadata(self, emotion, category=None):
        cat = category.lower() if category else 'tech'
        
        if cat == 'movies':
            if emotion in ['Happy', 'Surprised']:
                return {
                    'objectives': ["Master advanced cinematography techniques.", "Analyze post-production workflow.", "Implement color grading for mood."],
                    'industry_context': "Essential for <b>Directors & Cinematographers</b> working on high-budget feature films.",
                    'prerequisites': "Level: <b>Advanced</b> | Est. Time: <b>30 mins</b> | Pre-req: <i>Visual Storytelling</i>"
                }
            else:
                return {
                    'objectives': ["Identify different film genres.", "Understand basic camera angles.", "Recognize famous directors."],
                    'industry_context': "Foundation for <b>Film Studies</b> and aspiring content creators.",
                    'prerequisites': "Level: <b>Beginner</b> | Est. Time: <b>15 mins</b>"
                }
        elif cat == 'arts':
            return {
                'objectives': ["Explore various art periods.", "Understand color theory.", "Apply basic sketching techniques."],
                'industry_context': "Critical for <b>UI/UX Designers</b> and <b>Visual Artists</b>.",
                'prerequisites': "Level: <b>General</b> | Est. Time: <b>20 mins</b>"
            }
            
        # Default Tech Metadata
        if emotion in ['Happy', 'Surprised']:
            return {
                'objectives': [
                    "Analyze Python's memory management model (References vs Objects).",
                    "Evaluate the performance implications of list comprehensions.",
                    "Apply advanced variable scope rules (Global vs Local)."
                ],
                'industry_context': "Critical for <b>Backend Engineering</b> and <b>Data Science pipelines</b> where memory optimization reduces cloud costs.",
                'prerequisites': "Level: <b>Advanced</b> | Est. Time: <b>25 mins</b> | Pre-req: <i>Control Flow</i>"
            }
        elif emotion in ['Sad', 'Frustrated', 'Confused']:
            return {
                'objectives': [
                    "Identify the basic syntax for creating variables.",
                    "Distinguish between Integers, Strings, and Booleans.",
                    "Execute simple print statements to debug code."
                ],
                'industry_context': "Fundamental for <b>Automation Scripts</b> and <b>Web Testing</b> (Selenium/Playwright).",
                'prerequisites': "Level: <b>Beginner</b> | Est. Time: <b>10 mins</b> | Pre-req: <i>None</i>"
            }
        else: # Neutral, Bored
            return {
                'objectives': [
                    "Demonstrate mastery of Python data types.",
                    "Write clean, PEP-8 compliant assignment statements.",
                    "Solve common logic puzzles using variables."
                ],
                'industry_context': "Used daily in <b>Software Development</b> for feature implementation and API integration.",
                'prerequisites': "Level: <b>Intermediate</b> | Est. Time: <b>15 mins</b> | Pre-req: <i>Basic Math</i>"
            }

    def get_interesting_story(self, emotion, category=None):
        cat = category.lower() if category else 'tech'
        
        if cat == 'movies':
            stories = {
                'Happy': {'title': 'The Film Festival 🏆', 'task': 'Your short film just got selected! Choose the perfect energetic track to play during the opening credits.', 'reward': 'Badge: Gala Director 🎬'},
                'Surprised': {'title': 'The Hidden Camera 📸', 'task': 'You found a secret reel in the archives! What unknown masterpiece is hidden in these frames?', 'reward': 'Badge: Archive Hunter 🎞️'},
                'Neutral': {'title': 'The Sound Stage 🏗️', 'task': 'Organize the lighting for today\'s shoot. Steady preparation makes for a great film.', 'reward': 'Badge: Set Designer 💡'}
            }
        else: # Default/Tech
            stories = {
                'Happy': {
                    'title': 'The Solar System Optimizer 🚀',
                    'task': 'Our Martian colony needs a super-efficient script to manage oxygen flow. Use your high-energy focus to write a list comprehension that calculates consumption rates!',
                    'reward': 'Badge: Martian Architect 🎖️'
                },
                'Sad': {
                    'title': 'The Lighthouse Keeper 🕯️',
                    'task': 'It\'s a quiet night at the digital harbor. Let\'s write a simple loop to keep the beacon shining. Just a few lines to light the way.',
                    'reward': 'Badge: Harbor Master ⚓'
                },
                'Frustrated': {
                    'title': 'The Cyber-Wall Decryption 🧩',
                    'task': 'We have a complex lock here. Don\'t rush! Let\'s break it into 3 small steps. First, just identify the variable key.',
                    'reward': 'Badge: Code Breaker 🗝️'
                },
                'Surprised': {
                    'title': 'The Alien Signal 👽',
                    'task': 'An unknown signal just arrived! Use your curiosity to decode its pattern using a while loop. What could it be?',
                    'reward': 'Badge: First Contact 🛸'
                },
                'Bored': {
                    'title': 'The Neon Glitch Hunt 🎮',
                    'task': 'The game world is glitching! Can you find the 3 bugs in this script to restore the neon city? Fast correct answers earn double points!',
                    'reward': 'Badge: Glitch Hunter 🧬'
                },
                'Neutral': {
                    'title': 'The City Planner 🏙️',
                    'task': 'Build a more efficient road system using dictionaries to map coordinates. Steady work builds a great city!',
                    'reward': 'Badge: Urban Engineer 🏗️'
                }
            }
        return stories.get(emotion, stories.get('Neutral', {}))

    def get_message(self, emotion):
        """
        Returns a random encouraging message based on emotion.
        """
        messages = self.messages.get(emotion, self.messages['Neutral'])
        return random.choice(messages)

    def generate_content(self, emotion, content_type='all', category=None, language='english'):
        """
        Generate complete content package with Category and Language support
        """
        content = {
            'emotion': emotion,
            'message': self.get_message(emotion),
            'learning_strategy': self.get_learning_strategy(emotion),
            'concept': self.get_concept_lesson(emotion, category=category),
            'syllabus': self.get_curriculum_metadata(emotion, category=category),
            'story_mission': self.get_interesting_story(emotion, category=category),
            'music': self.get_music(emotion, category=category, language=language) # Language-aware Music
        }
        if content_type in ['quiz', 'all']:
            # For specific categories, we provide the category quiz pool
            topic = category if category and category in self.quizzes else 'python_basics'
            content['quiz'] = self.get_quiz(emotion, topic=topic, language=language) # Language-aware Quiz
            
        if content_type in ['video', 'all']:
            content['video'] = self.get_video(emotion, category=category, language=language) # Language-aware Video
            
        emoji_map = {
            'Happy': '😊', 'Neutral': '🙂', 'Surprised': '😲',
            'Confused': '🤔', 'Frustrated': '😤', 'Sad': '😢', 'Bored': '😴'
        }
        content['emoji'] = emoji_map.get(emotion, '🙂')
        return content
