
from sentence_transformers import SentenceTransformer, util
import nltk

info = ("\n Done! Ping me if you need more info ⚡ Our team is always happy to provide more details.\n"
    "You can reach out to us directly:\n"
    "📞 +92 312 1464785\n"
    "📸 Instagram: https://www.instagram.com/jallo_fc\n"
    "We'd love to help you and share more information!")

questions = [
    "Assalamu Alaikum",
    "Hi",
    "Hello",
    "Hey",
    "Good morning",
    "Good afternoon",
    "Good evening",
    "Are you there?",
    "Can you talk?",
    "What's up?",
    "How's your day going?",
    "How are you?",
    "Who is the youngest players?",
    "What is Jallo FC?",
    "Who is the president of Jallo FC?",
    "Who are the members of the Jallo Committee?",
    "Who is Ghulam Sarwar 'Teddy'?",
    "Who are the coaches of Jallo FC?",
    "Who is the current captain of Jallo FC?",
    "Who are the senior players of Jallo FC?",
    "Who are the junior players of Jallo FC?",
    "Who are the senior goalkeepers of Jallo FC?",
    "Who is the junior goalkeeper of Jallo FC?",
    "Who are the sponsors of Jallo FC?",
    "When does training take place?",
    "Where does Jallo FC practice?",
    "Who manages the ground?",
    "How can someone join Jallo FC?",
    "When are matches played?",
    "How do players get equipment?",
    "Ok",
    "Okay",
    "Good",
    "Great",
    "Nice",
    "Alright",
    "Perfect",
    "Cool",
    "Fine",
    "Sure",
    "Done",
    "Alright then",
    "Sounds good",
    "Good enough",
    "All good",
    "Great enough",
    "Fair enough"
]

answers = [
    "Wa Alaikum Assalam! How can I help you today?",
    "Hello! How can I assist you?",
    "Hi there! What can I do for you?",
    "Hey! I hope you are doing well.",
    "Good morning! How's your day so far?",
    "Good afternoon! How can I help you today?",
    "Good evening! Hope you had a great day.",
    "Yes, I am here! How can I help?",
    "Yes, I can talk! What would you like to ask?",
    "Not much!",
    "My day is going well!",
    "I'm doing great! Thank you for asking. How about you?\n"+info,
    "All our junior players are the youngest in our team, including Zawar Ahmad (ME), Waqeed, Arslan, Rameez, Irfan, Ninja, Subhan, Fahad, and Ali. 🌟\n"+info,
    "Jallo FC is a football club located in Jallo Park.\n"+info,
    "The president of Jallo FC is Mian Abbas Sahab, who is also the All Pakistan Chief of Veterans.\n"+info,
    "The Jallo Committee members are Sayed Ali Raza, Rana Tayyab, and Mirza Jameel Baig.\n"+info,
    "Ghulam Sarwar 'Teddy' is Pakistan's top senior goal scorer and a legend of Jallo FC.\n"+info,
    "The coaches of Jallo FC are Rana Imran and Mian Abbas Sahab.\n"+info,
    "The current captain of Jallo FC is Rana Shamroz Sahab. The previous captain was Azhar Jutt.\n"+info,
    "Senior players include Umar Bhai, Usman Bhai, Hafiz Umar, Munir Jutt, Jaffer Bhai, Ateeq Bhai, Shafiq Bhai, Raheel, Aneel, and Moiz.\n"+info,
    "Junior players include Zawar Ahmad (ME), Waqeed, Arslan Rameez, Irfan, Ninja, Hafiz Omar, Usman, Subhan, Fahad, and Ali.\n"+info,
    "Senior goalkeepers are Salman Butt, Azhar Jutt, and Qamar Bhai.\n"+info,
    "The junior goalkeeper is Hussnain.\n"+info,
    "The sponsors are Gouse Garden and Ali Villaz. Mian Abbas Sahab provides kits, shoes, and equipment.\n"+info,
    "Training takes place Monday to Thursday for stamina, pool-to-pool drills, and ball & without-ball practice. Friday to Sunday is mostly for matches if the ground is suitable.\n"+info,
    "Jallo FC practices at the Jallo Football Ground in Jallo Park.\n"+info,
    "The ground is managed by the captain, Rana Shamroz Sahab, Irfan Akbar.\n"+info,
    "To join Jallo FC, a player must attend trials or practice sessions and get approval from the coaches.\n"+info,
    "Matches are mostly played on Friday, Saturday, and Sunday.\n"+info,
    "Players receive equipment, including kits and shoes, from the club sponsors.\n"+info,
    "Ok! Let me know if you need anything else 🙂\n" + info,
    "Okay! Happy to help anytime 🙂\n" + info,
    "Good! If you need more info, just ask 👍\n" + info,
    "Great! Let me know if you want anything else 🙂\n" + info,
    "Nice! Feel free to ask more 😊\n" + info,
    "Alright! I'm here if you need more details 👍\n" + info,
    "Perfect! Ask anytime if you want something else 😊\n" + info,
    "Cool! You can ask more whenever you want 😎\n" + info,
    "Fine! Let me know if you want more help 🙂\n" + info,
    "Sure! I'm always here to help 👍\n" + info,
    "Done! If there's more, feel free to ask 😊\n" + info,
    "Alright then! Let me know if you need anything else 🙂\n" + info,
    "Sounds good! Ask more whenever you're ready 👍\n" + info,
    "Good enough! If you want more info, just let me know 🙂\n" + info,
    "All good! Happy to help further anytime 😊\n" + info,
    "Great enough! If you need anything else, I'm here 👍\n" + info,
    "Fair enough! Feel free to ask anything else 🙂\n" + info
]

model = SentenceTransformer('all-MiniLM-L6-v2')


def process(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    return " ".join(text)


pro_question = [process(q) for q in questions]


embed_question = model.encode(pro_question)


print(" \n Chatbot is ready! type your question. \n")



def get_response(user_input):

    if user_input.lower() in ["exit","quit","bye"]:
        return  "chatbot: Goodbye! Have a great day!😊"+info
    
    
    user_q = process(user_input)

    embed_user = model.encode(user_q)

    scores = util.cos_sim(embed_user, embed_question)
   
    best_idx = int(scores[0].argmax().item())
    
    return answers[best_idx]
    
   
   

