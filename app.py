from flask import Flask, render_template

app = Flask(__name__)

# Static list of photos
photos = [
    {'id':1,'title':'Silent Glow','description':'A single soft light glowing in the dark.','filename':'ph1.jpg'},
    {'id':2,'title':'Burning Passion','description':'Bright flames rising with warmth and energy.','filename':'fire.jpg'},
    {'id':3,'title':'Golden Lights','description':'Hundreds of tiny oil lamps glow together, forming a beautiful sea of golden lights.','filename':'ph3.jpg'},
    {'id':4,'title':'Sunset Silhouette','description':'Warm sunset light fading behind dark trees and rooftops.','filename':'ph4.jpg'},
    {'id':5,'title':'Crescent Calm','description':'A delicate crescent moon gloeing in the eveing sky.','filename':'ph5.jpg'},
    {'id':6,'title':'Moonlit Stillness','description':'A soft moon shining quietly above shadowed trees.','filename':'ph6.jpg'},
    {'id':7,'title':'Peaceful journey','description':'A quiet boat ride across calm waters surrounded by hills.','filename':'p7.jpg'},
    {'id':8,'title':'Sunset','description':'A drak landscape featuring a bright moon.','filename':'ph8.jpg'},
    {'id':9,'title':'Night view','description':'Sunset serenity.','filename':'ph9.jpg'},
]

@app.route('/')
def home():
    return render_template('home.html', photos=photos[:3])  # Show 3 featured in home

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html', photos=photos)

@app.route('/photo/<int:photo_id>')
def photo(photo_id):
    photo_item = next((p for p, i in zip(photos, range(len(photos))) if p['id']==photo_id), None)
    if not photo_item:
        return "Photo not found", 404

    # Find index of current photo
    index = next(i for i, p in enumerate(photos) if p['id']==photo_id)

    # Previous and Next photo IDs (loop around)
    prev_photo = photos[index - 1] if index > 0 else photos[-1]
    next_photo = photos[index + 1] if index < len(photos) - 1 else photos[0]

    return render_template('photo.html', photo=photo_item, prev_photo=prev_photo, next_photo=next_photo)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', photos=photos)

if __name__ == '__main__':
    app.run(debug=True)