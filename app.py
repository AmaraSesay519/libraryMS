from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Connect to your PostgreSQL database
# Format: postgresql://username:password@localhost:5432/database_name
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:AMARA10519@localhost:5432/library2_db'
db = SQLAlchemy(app)

@app.route('/')
def home():
    return render_template('index.html')

# This is our Book model - it matches the "books" table we made
class Book(db.Model):
    __tablename__ = 'books'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    year_published = db.Column(db.Integer)
    available = db.Column(db.Boolean, default=True)

    # This turns a Book into simple data we can send back as JSON
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "year_published": self.year_published,
            "available": self.available
        }

# ---------- CREATE ----------
@app.route('/books', methods=['POST'])
def create_book():
    data = request.get_json()
    new_book = Book(
        title=data['title'],
        author=data['author'],
        year_published=data.get('year_published'),
        available=data.get('available', True)
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict()), 201

# ---------- READ (all books) ----------
@app.route('/books', methods=['GET'])
def get_books():
    books = Book.query.all()
    return jsonify([book.to_dict() for book in books])

# ---------- READ (one book) ----------
@app.route('/books/<int:id>', methods=['GET'])
def get_book(id):
    book = Book.query.get_or_404(id)
    return jsonify(book.to_dict())

# ---------- UPDATE ----------
@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = Book.query.get_or_404(id)
    data = request.get_json()
    book.title = data.get('title', book.title)
    book.author = data.get('author', book.author)
    book.year_published = data.get('year_published', book.year_published)
    book.available = data.get('available', book.available)
    db.session.commit()
    return jsonify(book.to_dict())

# ---------- DELETE ----------
@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.delete(book)
    db.session.commit()
    return jsonify({"message": "Book deleted successfully"}) 

if __name__ == '__main__':
    app.run(debug=True)