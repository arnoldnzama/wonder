import re

html_filepath = 'h:/wonder/index.html'

with open(html_filepath, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Insert Stats right after Hero Section
stats_html = """    <!-- Stats dynamiques -->
    <section class="stats-section">
        <div class="container">
            <div class="stats-grid reveal">
                <!-- Stat 1 -->
                <div class="stat-card">
                    <img src="hero/secteurs.png" alt="Organisations Accompagnées" class="stat-bg">
                    <div class="stat-content">
                        <div class="stat-number">150+</div>
                        <div class="stat-label">Organisations Accompagnées</div>
                    </div>
                </div>
                <!-- Stat 2 -->
                <div class="stat-card">
                    <img src="hero/Expertises.png" alt="Secteurs d'Expertise" class="stat-bg">
                    <div class="stat-content">
                        <div class="stat-number">12</div>
                        <div class="stat-label">Secteurs d'Expertise</div>
                    </div>
                </div>
                <!-- Stat 3 -->
                <div class="stat-card">
                    <img src="hero/contact.png" alt="Clients Satisfaits" class="stat-bg">
                    <div class="stat-content">
                        <div class="stat-number">98%</div>
                        <div class="stat-label">Clients Satisfaits</div>
                    </div>
                </div>
            </div>
        </div>
    </section>

"""
hero_end_marker = '    </section>\n\n    <!-- Notre Cabinet -->'
html = html.replace(hero_end_marker, '    </section>\n\n' + stats_html + '    <!-- Notre Cabinet -->')

# 2. Replace Notre Cabinet
old_cabinet_start = '    <!-- Notre Cabinet -->\n    <section id="cabinet" class="bg-gray-light">'
old_cabinet_end = '    </section>\n\n    <!-- Nos Valeurs Premium -->'
cabinet_html = """    <!-- Notre Cabinet -->
    <section id="cabinet" class="cabinet-bg-section">
        <div class="cabinet-bg-overlay"></div>
        <div class="container reveal">
            <div style="max-width: 800px;">
                <span class="section-subtitle" style="color: var(--accent-gold);">Excellence Internationale</span>
                <h2 class="section-title">Notre Cabinet</h2>
                <p>Wonder Consulting RH est un cabinet spécialisé en Ressources Humaines, Gestion des Talents et Transformation Organisationnelle. Nous accompagnons les entreprises dans la conception de stratégies RH sur mesure, le développement de leurs talents et la conduite de leurs transformations — avec une conviction profonde : le capital humain est le premier levier de croissance et de valeur durable.</p>
                <p>Nous recherchons l'excellence dans chacune de nos interventions, avec intégrité, confidentialité, et une forte orientation vers les résultats mesurables.</p>
                <a href="apropos.html" class="btn btn-primary mt-md">En savoir plus sur nous</a>
            </div>
        </div>
    </section>

    <!-- Nos Valeurs Premium -->"""
idx_start = html.find(old_cabinet_start)
idx_end = html.find(old_cabinet_end) + len('    </section>\n\n    <!-- Nos Valeurs Premium -->')
if idx_start != -1 and html.find(old_cabinet_end) != -1:
    html = html[:idx_start] + cabinet_html + html[idx_end - len('    <!-- Nos Valeurs Premium -->'):]

# 3. Replace Qui accompagnons-nous ?
old_qui = '    <!-- Qui accompagnons-nous ? -->\n    <section>'
old_qui_end = '    </section>\n\n    <!-- Notre Méthodologie'
qui_html = """    <!-- Qui accompagnons-nous ? -->
    <section>
        <div class="container">
            <div class="section-header reveal">
                <span class="section-subtitle">Notre Écosystème Client</span>
                <h2 class="section-title">Qui accompagnons-nous ?</h2>
                <p class="section-desc">Nous accompagnons les organisations de toutes tailles et de tous secteurs d'activité dans leurs projets RH et leurs transformations. Quelle que soit la maturité de votre fonction RH, nous adaptons notre accompagnement à vos enjeux, à votre environnement et à vos ambitions.</p>
            </div>
            
            <div class="expertises-grid reveal delay-100" style="margin-top: 3rem;">
                <div class="expertise-card" style="text-align: center; padding: 2rem;">
                    <div class="expertise-icon" style="justify-content: center;"><i class="ph-fill ph-buildings"></i></div>
                    <h3 style="margin-bottom: 0;">Grandes Entreprises</h3>
                </div>
                <div class="expertise-card" style="text-align: center; padding: 2rem;">
                    <div class="expertise-icon" style="justify-content: center;"><i class="ph-fill ph-storefront"></i></div>
                    <h3 style="margin-bottom: 0;">PME & ETI</h3>
                </div>
                <div class="expertise-card" style="text-align: center; padding: 2rem;">
                    <div class="expertise-icon" style="justify-content: center;"><i class="ph-fill ph-rocket"></i></div>
                    <h3 style="margin-bottom: 0;">Start-up & Croissance</h3>
                </div>
                <div class="expertise-card" style="text-align: center; padding: 2rem;">
                    <div class="expertise-icon" style="justify-content: center;"><i class="ph-fill ph-bank"></i></div>
                    <h3 style="margin-bottom: 0;">Institutions Publiques</h3>
                </div>
                <div class="expertise-card" style="text-align: center; padding: 2rem;">
                    <div class="expertise-icon" style="justify-content: center;"><i class="ph-fill ph-globe"></i></div>
                    <h3 style="margin-bottom: 0;">Organisations Internationales</h3>
                </div>
                <div class="expertise-card" style="text-align: center; padding: 2rem;">
                    <div class="expertise-icon" style="justify-content: center;"><i class="ph-fill ph-hands-clapping"></i></div>
                    <h3 style="margin-bottom: 0;">ONG & Associations</h3>
                </div>
            </div>
        </div>
    </section>

    <!-- Notre Méthodologie"""
idx_qui = html.find(old_qui)
idx_qui_end = html.find(old_qui_end) + len('    </section>\n\n    <!-- Notre Méthodologie')
if idx_qui != -1 and html.find(old_qui_end) != -1:
    html = html[:idx_qui] + qui_html + html[idx_qui_end - len('    <!-- Notre Méthodologie'):]


# 4. Replace CTA and insert 5 & 6 before footer
old_cta = '    <!-- CTA Premium -->\n    <section class="cta-section">'
old_footer = '    <!-- Footer Premium -->'
cta_html = """    <!-- CTA Premium -->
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

    <!-- Ils Nous Font Confiance -->
    <section class="partners-section bg-gray-light">
        <div class="container">
            <div class="section-header reveal">
                <span class="section-subtitle">Nos Partenaires</span>
                <h2 class="section-title">Ils nous font confiance</h2>
            </div>
            
            <div class="partners-marquee reveal delay-100">
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--gray-medium); display: flex; align-items: center; gap: 0.5rem;"><i class="ph ph-buildings"></i> PARTENAIRE 1</div>
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--gray-medium); display: flex; align-items: center; gap: 0.5rem;"><i class="ph ph-bank"></i> PARTENAIRE 2</div>
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--gray-medium); display: flex; align-items: center; gap: 0.5rem;"><i class="ph ph-storefront"></i> PARTENAIRE 3</div>
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--gray-medium); display: flex; align-items: center; gap: 0.5rem;"><i class="ph ph-rocket"></i> PARTENAIRE 4</div>
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--gray-medium); display: flex; align-items: center; gap: 0.5rem;"><i class="ph ph-globe"></i> PARTENAIRE 5</div>
            </div>
        </div>
    </section>

    <!-- Vous parlez de nous ! -->
    <section style="margin-bottom: 4rem;">
        <div class="container">
            <div class="section-header reveal">
                <span class="section-subtitle">Témoignages</span>
                <h2 class="section-title">Vous parlez de nous !</h2>
            </div>
            
            <div class="testimonials-grid reveal delay-100">
                <div class="testimonial-item">
                    <i class="ph-fill ph-quotes testimonial-quote-icon"></i>
                    <p class="testimonial-text">"L'accompagnement de Wonder Consulting RH a été déterminant dans notre transformation organisationnelle. Une équipe réactive, experte et véritablement à l'écoute de nos enjeux."</p>
                    <div class="testimonial-author">Directeur Général</div>
                    <div class="testimonial-role">Secteur Bancaire</div>
                </div>
                <div class="testimonial-item">
                    <i class="ph-fill ph-quotes testimonial-quote-icon"></i>
                    <p class="testimonial-text">"Grâce à leur expertise en recrutement, nous avons pu structurer notre pôle direction avec des talents exceptionnels qui partagent pleinement notre culture d'entreprise."</p>
                    <div class="testimonial-author">DRH Groupe</div>
                    <div class="testimonial-role">Industrie</div>
                </div>
                <div class="testimonial-item">
                    <i class="ph-fill ph-quotes testimonial-quote-icon"></i>
                    <p class="testimonial-text">"Un audit RH rigoureux et des recommandations pragmatiques. Nous avons gagné en efficacité et en sérénité dans la gestion quotidienne de nos ressources humaines."</p>
                    <div class="testimonial-author">Fondateur</div>
                    <div class="testimonial-role">Tech & Innovation</div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer Premium -->"""
idx_cta = html.find(old_cta)
idx_footer = html.find(old_footer)
if idx_cta != -1 and idx_footer != -1:
    html = html[:idx_cta] + cta_html + html[idx_footer + len('    <!-- Footer Premium -->'):]

with open(html_filepath, 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html successfully updated, preserving other sections.")
