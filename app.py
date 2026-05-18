from flask import Flask, render_template, jsonify
import os
import docx

app = Flask(__name__, template_folder='.')

DONNEES_CHAPITRES = {
    'chap1': {
        'titre': "Chapitre 1 : La Rencontre",
        'synopsis': "Entre rires partagés et défis absurdes sur le serveur de la Paff Society, Shark et Mattéo tissent une complicité inattendue ..."
    },
    'chap2': {
        'titre': "Chapitre 2 : Kirikou",
        'synopsis': "La relation entre Shark et Mattéo devient l'attraction principale du serveur, passant par un mariage et l'adoption d'un enfant ..."
    },
    'chap3': {
        'titre': "Chapitre 3 : ZogaDeZoga",
        'synopsis': "Un mystérieux inconnu commence à tourner autour de Shark, s'imposant dans son quotidien avec une facilité troublante ..."
    },
    'chap4': {
        'titre': "Chapitre 4 : Doutes",
        'synopsis': "Lassé par la froideur qui s'installe, Mattéo se tourne vers d'autres membres, notamment un ..."
    },
    'chap5': {
        'titre': "Chapitre 5 : Distance",
        'synopsis': "Alors que le lien entre Shark et Mattéo semble sur le point de se briser définitivement, le poids des non-dits et de la jalousie atteint son paroxysme ..."
    },
    'chap6': {
        'titre': "Chapitre 6 : Le Duel",
        'synopsis': "Shark et Mattéo sont mennés sur les terres de l'insaisissable Empereur Gooning pour un affrontement aussi acharné qu'inattendu ..."
    },
    'extra': {
        'titre': "Chapitre Extra",
        'synopsis': "L'orage semble enfin passé pour Shark et Mattéo, qui savourent le retour au calme dans l'intimité rassurante de leur foyer ...",
    }
}

@app.route('/')
def accueil():
    fichiers = os.listdir('docx')
    noms_chapitres = [f.replace('.docx', '') for f in fichiers if f.endswith('.docx')]
    
    noms_chapitres.sort(key=lambda x: float('inf') if x == 'extra' else int(''.join(filter(str.isdigit, x)) or 0))
    
    liste_chapitres = []
    for nom in noms_chapitres:
        infos = DONNEES_CHAPITRES.get(nom, {'titre': nom.upper(), 'synopsis': "Aucun synopsis."})
        liste_chapitres.append({
            'id': nom,
            'titre_bouton': infos['titre'],
            'synopsis': infos['synopsis']
        })
        
    return render_template('index.html', chapitres=liste_chapitres)

@app.route('/get_chapitre/<nom_chapitre>')
def get_chapitre(nom_chapitre):
    fichiers = os.listdir('docx')
    noms_chapitres = [f.replace('.docx', '') for f in fichiers if f.endswith('.docx')]
    noms_chapitres.sort(key=lambda x: float('inf') if x == 'extra' else int(''.join(filter(str.isdigit, x)) or 0))
    
    prev_id = None
    next_id = None
    if nom_chapitre in noms_chapitres:
        idx = noms_chapitres.index(nom_chapitre)
        if idx > 0:
            prev_id = noms_chapitres[idx - 1]
        if idx < len(noms_chapitres) - 1:
            next_id = noms_chapitres[idx + 1]

    chemin_docx = os.path.join('docx', f"{nom_chapitre}.docx")
    contenu_texte = ""
    
    infos = DONNEES_CHAPITRES.get(nom_chapitre, {'titre': nom_chapitre.upper()})
    titre_personnalise = infos['titre']
    
    if os.path.exists(chemin_docx):
        try:
            doc = docx.Document(chemin_docx)
            list_paragraphes = []
            
            for para in doc.paragraphs:
                if para.text.strip():
                    list_paragraphes.append(para.text)
            
            contenu_texte = "<br><br>".join(list_paragraphes)
            
        except Exception as e:
            contenu_texte = f"Erreur lors de la lecture du fichier Word : {str(e)}"
    else:
        contenu_texte = f"Le fichier Word ({nom_chapitre}.docx) est introuvable."
            
    return jsonify({
        'titre': titre_personnalise,
        'texte': contenu_texte,
        'audio_url': f"/static/audio/{nom_chapitre}.mp3",
        'prev_id': prev_id,
        'next_id': next_id
    })

if __name__ == '__main__':
    app.run(debug=True)