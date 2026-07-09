import re
import glob

# 1. Gather logos
logos = glob.glob('h:/wonder/part/*.*')
logos_html = ""
for logo in logos:
    filename = logo.replace('\\', '/').split('/')[-1]
    logos_html += f'                <img src="part/{filename}" alt="Partenaire" class="partner-logo">\n'

# 2. Fix index.html
with open('h:/wonder/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# We need to extract "Qui accompagnons-nous ?" to move it to apropos.html
qui_start = html.find('    <!-- 3. Qui accompagnons-nous ? -->')
qui_end = html.find('    <!-- 4. Échangeons sur vos projets -->')
if qui_start != -1 and qui_end != -1:
    qui_html = html[qui_start:qui_end]
else:
    # Maybe it was not numbered like that, let's try standard
    qui_start = html.find('    <!-- Qui accompagnons-nous ? -->')
    qui_end = html.find('    <!-- CTA Premium -->')
    if qui_end == -1:
        qui_end = html.find('    <!-- 4. Échangeons sur vos projets -->')
    qui_html = html[qui_start:qui_end]

# Now let's just rewrite the middle of index.html entirely, to be perfectly clean.
# We keep Hero (ends at `    </section>\n\n    <!-- 1. Stats dynamiques -->`)
# and we keep Footer (starts at `    <!-- Footer Premium -->`)

hero_end = html.find('    </section>\n\n    <!-- 1. Stats dynamiques -->')
if hero_end == -1:
    hero_end = html.find('    </section>\n\n    <!-- Stats dynamiques -->')
if hero_end == -1:
    hero_end = html.find('    </section>\n\n    <!-- Notre Cabinet -->')

footer_start = html.find('    <!-- Footer Premium -->')

# The new middle content for index.html
new_middle = f"""    <!-- 1. Stats -->
    <section class="stats-section bg-gray-light" style="padding: 6rem 0;">
        <div class="container">
            <div class="section-header reveal text-center" style="margin-bottom: 4rem;">
                <h2 class="section-title">Nous aidons les entreprises et leurs talents à prospérer</h2>
                <p class="section-desc" style="max-width: 800px; margin: 0 auto;">Grâce à notre expertise pointue et notre approche sur mesure, nous transformons votre potentiel en performance durable.</p>
            </div>
            <div class="stats-grid reveal" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 3rem;">
                <!-- Stat 1 -->
                <div style="text-align: center;">
                    <img src="hero/secteurs.png" alt="Organisations Accompagnées" style="width: 100%; height: 250px; object-fit: cover; border-radius: var(--border-radius-lg); margin-bottom: 1.5rem; box-shadow: var(--shadow-md);">
                    <div style="font-size: 3.5rem; font-weight: 700; color: var(--primary-color); line-height: 1;">150+</div>
                    <div style="font-size: 1.25rem; font-weight: 600; color: var(--gray-dark); margin-top: 0.5rem;">Organisations Accompagnées</div>
                </div>
                <!-- Stat 2 -->
                <div style="text-align: center;">
                    <img src="hero/Expertises.png" alt="Secteurs d'Expertise" style="width: 100%; height: 250px; object-fit: cover; border-radius: var(--border-radius-lg); margin-bottom: 1.5rem; box-shadow: var(--shadow-md);">
                    <div style="font-size: 3.5rem; font-weight: 700; color: var(--primary-color); line-height: 1;">12</div>
                    <div style="font-size: 1.25rem; font-weight: 600; color: var(--gray-dark); margin-top: 0.5rem;">Secteurs d'Expertise</div>
                </div>
                <!-- Stat 3 -->
                <div style="text-align: center;">
                    <img src="hero/contact.png" alt="Clients Satisfaits" style="width: 100%; height: 250px; object-fit: cover; border-radius: var(--border-radius-lg); margin-bottom: 1.5rem; box-shadow: var(--shadow-md);">
                    <div style="font-size: 3.5rem; font-weight: 700; color: var(--primary-color); line-height: 1;">98%</div>
                    <div style="font-size: 1.25rem; font-weight: 600; color: var(--gray-dark); margin-top: 0.5rem;">Clients Satisfaits</div>
                </div>
            </div>
        </div>
    </section>

    <!-- 2. Notre Cabinet -->
    <section id="cabinet" class="cabinet-bg-section">
        <div class="cabinet-bg-overlay"></div>
        <div class="container reveal">
            <div style="max-width: 800px;">
                <span class="section-subtitle" style="color: var(--accent-gold);">Excellence Internationale</span>
                <h2 class="section-title">Votre organisation a un potentiel infini</h2>
                <p>Wonder Consulting RH est un cabinet spécialisé en Ressources Humaines, Gestion des Talents et Transformation Organisationnelle. Nous accompagnons les entreprises dans la conception de stratégies RH sur mesure, le développement de leurs talents et la conduite de leurs transformations — avec une conviction profonde : le capital humain est le premier levier de croissance et de valeur durable.</p>
                <p>Nous recherchons l'excellence dans chacune de nos interventions, avec intégrité, confidentialité, et une forte orientation vers les résultats mesurables.</p>
                <a href="apropos.html" class="btn btn-primary mt-md">En savoir plus sur nous</a>
            </div>
        </div>
    </section>

    <!-- 3. Échangeons sur vos projets -->
    <section class="cta-section" style="background: linear-gradient(135deg, var(--primary-dark), var(--primary-color));">
        <div class="container-narrow reveal text-center">
            <h2 class="section-title" style="color: white !important;">Échangeons sur vos projets</h2>
            <p style="color: rgba(255,255,255,0.9); font-size: 1.2rem; margin-bottom: 2rem;">Vous souhaitez structurer votre fonction RH, recruter les meilleurs talents, développer vos équipes ou conduire une transformation organisationnelle ?</p>
            <p style="color: white; font-size: 1.25rem; font-weight: 600; margin-bottom: 2.5rem;">Faisons équipe pour construire des solutions adaptées à vos ambitions.</p>
            
            <div style="display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;">
                <a href="contact.html" class="btn btn-accent" style="font-size: 1.1rem; padding: 1rem 2.5rem;">Prendre rendez-vous maintenant</a>
                <a href="tel:+33659613056" class="btn btn-outline" style="border-color: white; color: white; font-size: 1.1rem; padding: 1rem 2.5rem;">Nous appeler</a>
            </div>
        </div>
    </section>

    <!-- 4. Ils Nous Font Confiance -->
    <section class="partners-section bg-gray-light">
        <div class="container">
            <div class="section-header reveal text-center">
                <h2 class="section-title">Ils nous font confiance</h2>
            </div>
            
            <div class="partners-marquee reveal delay-100">
{logos_html}
            </div>
        </div>
    </section>

    <!-- 5. Vous parlez de nous ! -->
    <section style="margin-bottom: 4rem; margin-top: 4rem;">
        <div class="container">
            <div class="section-header reveal text-center">
                <h2 class="section-title">Vous parlez de nous !</h2>
            </div>
            
            <div class="testimonials-grid reveal delay-100">
                <div class="testimonial-item text-center">
                    <i class="ph-fill ph-quotes testimonial-quote-icon" style="display: block; text-align: center;"></i>
                    <p class="testimonial-text">"L'accompagnement de Wonder Consulting RH a été déterminant dans notre transformation organisationnelle. Une équipe réactive, experte et véritablement à l'écoute de nos enjeux."</p>
                    <div class="testimonial-author">Directeur Général</div>
                    <div class="testimonial-role">Secteur Bancaire</div>
                </div>
                <div class="testimonial-item text-center">
                    <i class="ph-fill ph-quotes testimonial-quote-icon" style="display: block; text-align: center;"></i>
                    <p class="testimonial-text">"Grâce à leur expertise en recrutement, nous avons pu structurer notre pôle direction avec des talents exceptionnels qui partagent pleinement notre culture d'entreprise."</p>
                    <div class="testimonial-author">DRH Groupe</div>
                    <div class="testimonial-role">Industrie</div>
                </div>
                <div class="testimonial-item text-center">
                    <i class="ph-fill ph-quotes testimonial-quote-icon" style="display: block; text-align: center;"></i>
                    <p class="testimonial-text">"Un audit RH rigoureux et des recommandations pragmatiques. Nous avons gagné en efficacité et en sérénité dans la gestion quotidienne de nos ressources humaines."</p>
                    <div class="testimonial-author">Fondateur</div>
                    <div class="testimonial-role">Tech & Innovation</div>
                </div>
            </div>
        </div>
    </section>

"""

new_index_html = html[:hero_end+14] + "\n" + new_middle + html[footer_start:]

with open('h:/wonder/index.html', 'w', encoding='utf-8') as f:
    f.write(new_index_html)

print("index.html updated successfully.")

# 3. Add "Qui accompagnons-nous ?" to apropos.html
with open('h:/wonder/apropos.html', 'r', encoding='utf-8') as f:
    apropos_html = f.read()

# We will inject it right before the CTA or Footer
apropos_footer_start = apropos_html.find('    <!-- Footer Premium -->')
if apropos_footer_start != -1:
    new_apropos = apropos_html[:apropos_footer_start] + qui_html + "\n" + apropos_html[apropos_footer_start:]
    with open('h:/wonder/apropos.html', 'w', encoding='utf-8') as f:
        f.write(new_apropos)
    print("apropos.html updated with 'Qui accompagnons-nous ?'.")
else:
    print("Could not find footer in apropos.html!")
