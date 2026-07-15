from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.get("/")
def home():
    return """
    <h1>Secure CI/CD Demo App</h1>
    <p>Try: <a href='/health'>/health</a></p>
    <form action='/search'>
      <input name='q' placeholder='search term'>
      <button type='submit'>Search</button>
    </form>
    """

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/search")
def search():
    q = request.args.get("q", "")
    # Fixed version: Jinja escapes user input by default.
    return render_template_string("<h2>Search results for: {{ q }}</h2>", q=q)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
