import gradio as gr

def analyser_humeur(texte):
    texte = texte.lower()
    
    mots_positifs = ["bien", "super", "heureux", "content", "joie", "excellent", 
                     "magnifique", "parfait", "génial", "amour", "beau", "bon"]
    mots_negatifs = ["mal", "triste", "nul", "horrible", "mauvais", "peur", 
                     "colère", "hate", "déteste", "affreux", "terrible", "déprimé"]
    
    score_pos = sum(1 for mot in mots_positifs if mot in texte)
    score_neg = sum(1 for mot in mots_negatifs if mot in texte)
    
    if score_pos > score_neg:
        return " Humeur POSITIVE", f"Score positif : {score_pos} | Score négatif : {score_neg}"
    elif score_neg > score_pos:
        return " Humeur NÉGATIVE", f"Score positif : {score_pos} | Score négatif : {score_neg}"
    else:
        return " Humeur NEUTRE", f"Aucun mot clé détecté ou scores égaux"

with gr.Blocks(title="Détecteur d'Humeur") as app:
    gr.Markdown("# Détecteur d'Humeur par Texte")
    gr.Markdown("Écris une phrase et l'app analyse ton humeur !")
    
    with gr.Row():
        texte_input = gr.Textbox(
            label="Ta phrase ici",
            placeholder="Ex: Je suis très heureux aujourd'hui !",
            lines=3
        )
    
    bouton = gr.Button("Analyser", variant="primary")
    
    with gr.Row():
        resultat = gr.Textbox(label="Résultat")
        detail = gr.Textbox(label="Détail du score")
    
    bouton.click(
        fn=analyser_humeur,
        inputs=texte_input,
        outputs=[resultat, detail]
    )

app.launch()
