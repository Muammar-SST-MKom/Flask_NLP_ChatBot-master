from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
from chatterbot.trainers import ChatterBotCorpusTrainer
# Creating ChatBot Instance
CB = ChatBot('ChatBot')
 # Training with Personal Ques & Ans
conversation = [
    "Halo",
    "Hai!",
    "Bagaimana kabarmu?",
    "Aku baik-baik saja.",
    "Terima kasih kembali.",
    "Siapa yang mengembangkanmu",
    "Saya dikembangkan oleh muammar"
]
trainer = ListTrainer(CB)
trainer.train(conversation)
# # Training with English Corpus Data
trainer_corpus = ChatterBotCorpusTrainer(CB)
trainer_corpus.train('chatterbot.corpus.english')
