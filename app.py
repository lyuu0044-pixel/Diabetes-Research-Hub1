from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # 这里可以添加糖尿病相关的变量传给网页
    research_topic = "糖尿病早期筛查"
    return render_template('index.html', topic=research_topic)

if __name__ == '__main__':
    app.run()