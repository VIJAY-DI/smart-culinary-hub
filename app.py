from flask import Flask, render_template

app = Flask(__name__)

# Core Business Logic: In-memory menu data matrix
menu_catalog = {
    'item_1': {
        'name': 'Artisanal Avocado Toast',
        'price': 'Rs. 180',
        'image': 'avocado.png',
        'category': 'Breakfast'
    },
    'item_2': {
        'name': 'Smoked Salmon Bagel',
        'price': 'Rs. 240',
        'image': 'bagel.png',
        'category': 'Gourmet'
    },
    'item_3': {
        'name': 'Cold Brew Nitro Coffee',
        'price': 'Rs. 150',
        'image': 'coldbrew.png',
        'category': 'Beverages'
    }
}

@app.route('/')
def home():
    return render_template('welcome.html')

@app.route('/menu')
def show_menu():
    return render_template('menu.html', menu=menu_catalog)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)