from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 内存中的评论数据
comments = [{"user": "研究员A", "text": "有没有人尝试过低碳水饮食对血糖的改善效果？"}]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/news')
def news():
    return render_template('news.html')

@app.route('/papers')
def papers():
    return render_template('papers.html')

@app.route('/discussion', methods=['GET', 'POST'])
def discussion():
    if request.method == 'POST':
        user = request.form.get('user')
        text = request.form.get('text')
        if user and text:
            comments.append({"user": user, "text": text})
        return redirect(url_for('discussion'))
    return render_template('discussion.html', comments=comments)

@app.route('/ai-chat')
def ai_chat():
    return render_template('ai_chat.html')

@app.route('/games')
def games():
    return render_template('games.html')

if __name__ == '__main__':
    app.run()