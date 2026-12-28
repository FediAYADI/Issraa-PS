// SMARTBAT - Données produits et blog

const PRODUCTS = [
    {
        id: 'smartopret-sp1',
        name: 'SMARTOPRET® SP1',
        category: 'enduit',
        categoryLabel: 'Enduit Anti-Humidité',
        tag: 'Cachet Rouge',
        shortDesc: 'Enduit de rebouchage anti-humidité - Solution professionnelle contre les remontées capillaires',
        image: 'assets/products/smartopret-sp1.png',
        fiche: 'assets/fiches/smartopret-sp1.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartopret-sp1.pdf',
        gradient: 'linear-gradient(135deg, #c0392b, #e74c3c)',
        badge: 'Best Seller',
        description: 'Le SMARTOPRET® SP1 est un enduit de rebouchage à base de chaux hydraulique naturelle, spécialement formulé pour traiter les murs humides. Sa formule unique permet une excellente régulation de l\'humidité tout en assurant une parfaite adhérence sur tous types de supports.',
        applications: ['Traitement des murs humides intérieurs', 'Rebouchage avant pose de finition', 'Rénovation de maçonneries anciennes', 'Surfaces touchées par les remontées capillaires'],
        features: [
            { icon: 'fa-shield-alt', text: 'Anti-humidité performant' },
            { icon: 'fa-leaf', text: 'À base de chaux naturelle' },
            { icon: 'fa-clock', text: 'Séchage rapide' },
            { icon: 'fa-paint-brush', text: 'Excellente accroche' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg / Seau',
            'Consommation': '1.4 kg/m²/mm',
            'Épaisseur': '5 à 30 mm',
            'Temps de séchage': '24h',
            'Conservation': '12 mois en emballage fermé'
        }
    },
    {
        id: 'smartopret-sp2',
        name: 'SMARTOPRET® SP2',
        category: 'enduit',
        categoryLabel: 'Enduit Anti-Humidité',
        tag: 'Cachet Bleu',
        shortDesc: 'Enduit de lissage anti-humidité - Finition lisse pour murs traités',
        image: 'assets/products/smartopret-sp2.png',
        fiche: 'assets/fiches/smartopret-sp2.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartopret-sp2.pdf',
        gradient: 'linear-gradient(135deg, #2980b9, #3498db)',
        description: 'Le SMARTOPRET® SP2 complète parfaitement le SP1 en apportant une finition lisse aux surfaces traitées. Idéal en couche de finition avant peinture ou papier peint.',
        applications: ['Finition lisse après SP1', 'Lissage des murs intérieurs', 'Préparation avant peinture', 'Surfaces humides traitées'],
        features: [
            { icon: 'fa-shield-alt', text: 'Anti-humidité' },
            { icon: 'fa-magic', text: 'Finition lisse' },
            { icon: 'fa-leaf', text: 'Écologique' },
            { icon: 'fa-paint-roller', text: 'Apte peinture' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg / Seau',
            'Consommation': '1.2 kg/m²/mm',
            'Épaisseur': '0 à 5 mm',
            'Temps de séchage': '12h',
            'Conservation': '12 mois en emballage fermé'
        }
    },
    {
        id: 'smartetanche',
        name: 'SMARTÉTANCHE®',
        category: 'etancheite',
        categoryLabel: 'Étanchéité',
        tag: 'Mortier',
        shortDesc: 'Mortier d\'étanchéité mono-composant pour murs et sols enterrés',
        image: 'assets/products/smartetanche.png',
        fiche: 'assets/fiches/smartetanche.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartetanche.pdf',
        gradient: 'linear-gradient(135deg, #16a085, #1abc9c)',
        badge: 'Nouveau',
        description: 'SMARTÉTANCHE® est un mortier d\'étanchéité hydraulique mono-composant, prêt à l\'emploi. Il offre une protection durable contre les infiltrations d\'eau pour murs enterrés, citernes et bassins.',
        applications: ['Murs enterrés et caves', 'Citernes et bassins', 'Salles de bain (sous carrelage)', 'Terrasses et balcons'],
        features: [
            { icon: 'fa-tint-slash', text: 'Étanche à l\'eau' },
            { icon: 'fa-cube', text: 'Mono-composant' },
            { icon: 'fa-mountain', text: 'Résistance pression' },
            { icon: 'fa-recycle', text: 'Sans solvant' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '2 kg/m²/mm',
            'Épaisseur': '2 à 4 mm',
            'Temps de séchage': '24h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 's-pro',
        name: 'S-PRO®',
        category: 'enduit',
        categoryLabel: 'Enduit Monocouche',
        tag: 'Monocouche',
        shortDesc: 'Enduit monocouche pour façades intérieur et extérieur',
        image: 'assets/products/s-pro.png',
        fiche: 'assets/fiches/s-pro.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-s-pro.pdf',
        gradient: 'linear-gradient(135deg, #8e44ad, #9b59b6)',
        description: 'Le S-PRO® est un enduit monocouche prêt à l\'emploi pour application en une seule passe. Il assure imperméabilité, décoration et protection des façades.',
        applications: ['Façades extérieures', 'Murs intérieurs', 'Rénovation de bâtiments', 'Constructions neuves'],
        features: [
            { icon: 'fa-layer-group', text: 'Application monocouche' },
            { icon: 'fa-tint-slash', text: 'Imperméable' },
            { icon: 'fa-palette', text: 'Effet décoratif' },
            { icon: 'fa-sun', text: 'Résiste aux UV' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '15 kg/m²',
            'Épaisseur': '10 à 15 mm',
            'Temps de séchage': '48h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartfix-s100',
        name: 'SMARTFIX® S-100',
        category: 'colle',
        categoryLabel: 'Colle Carrelage',
        tag: 'Universel',
        shortDesc: 'Mortier-colle universel pour carrelage intérieur',
        image: 'assets/products/smartfix-s100.png',
        fiche: 'assets/fiches/smartfix-s100.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartfix-s100.pdf',
        gradient: 'linear-gradient(135deg, #d35400, #e67e22)',
        description: 'Mortier-colle ciment universel pour la pose de carrelage en intérieur sur supports neufs. Adapté pour murs et sols dans les pièces sèches.',
        applications: ['Pose de carrelage sol', 'Pose de carrelage mural', 'Pièces sèches intérieures', 'Supports béton et maçonnerie'],
        features: [
            { icon: 'fa-th-large', text: 'Pour carrelage' },
            { icon: 'fa-hand-holding', text: 'Bonne accroche' },
            { icon: 'fa-clock', text: 'Temps ouvert long' },
            { icon: 'fa-tools', text: 'Facile à appliquer' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '3-5 kg/m²',
            'Format carreaux': 'Jusqu\'à 30x30 cm',
            'Temps ouvert': '20 minutes',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartcol-s200',
        name: 'SMARTCOL® S-200',
        category: 'colle',
        categoryLabel: 'Colle Carrelage',
        tag: 'Int/Ext',
        shortDesc: 'Mortier-colle amélioré intérieur et extérieur',
        image: 'assets/products/smartcol-s200.png',
        fiche: 'assets/fiches/smartcol-s200.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartcol-s200.pdf',
        gradient: 'linear-gradient(135deg, #2c3e50, #34495e)',
        description: 'Mortier-colle amélioré classe C2 pour pose de carrelage en intérieur et extérieur. Résiste à l\'humidité et aux variations climatiques.',
        applications: ['Carrelage extérieur', 'Salles de bains et cuisines', 'Façades carrelées', 'Terrasses et balcons'],
        features: [
            { icon: 'fa-snowflake', text: 'Résiste au gel' },
            { icon: 'fa-tint', text: 'Anti-humidité' },
            { icon: 'fa-shield-alt', text: 'Classe C2' },
            { icon: 'fa-th', text: 'Tous formats' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '4-6 kg/m²',
            'Classe': 'C2 selon EN 12004',
            'Temps ouvert': '30 minutes',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartflex-s300',
        name: 'SMARTFLEX® S-300',
        category: 'colle',
        categoryLabel: 'Colle Carrelage',
        tag: 'Flexible',
        shortDesc: 'Mortier-colle flexible haute performance',
        image: 'assets/products/smartflex-s300.png',
        fiche: 'assets/fiches/smartflex-s300.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartflex-s300.pdf',
        gradient: 'linear-gradient(135deg, #c0392b, #e74c3c)',
        description: 'Mortier-colle flexible classe C2S1 pour pose de carrelage grand format et supports déformables. Idéal pour piscines et chauffage au sol.',
        applications: ['Carrelage grand format', 'Piscines et bassins', 'Sols chauffants', 'Supports déformables'],
        features: [
            { icon: 'fa-arrows-alt', text: 'Flexible C2S1' },
            { icon: 'fa-fire', text: 'Sols chauffants' },
            { icon: 'fa-water', text: 'Piscines' },
            { icon: 'fa-expand', text: 'Grands formats' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '5-7 kg/m²',
            'Classe': 'C2S1 selon EN 12004',
            'Temps ouvert': '30 minutes',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smarteco-s50',
        name: 'SMARTECO® S-50',
        category: 'colle',
        categoryLabel: 'Colle Carrelage',
        tag: 'Économique',
        shortDesc: 'Mortier-colle économique pour pose de carrelage standard',
        image: 'assets/products/smarteco-blanc.png',
        imageAlt: 'assets/products/smarteco-gris.png',
        fiche: 'assets/fiches/smarteco-s50.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smarteco-s50.pdf',
        gradient: 'linear-gradient(135deg, #95a5a6, #7f8c8d)',
        description: 'Mortier-colle économique pour pose de carrelage classique en intérieur. Disponible en blanc et gris.',
        applications: ['Pose de carrelage standard', 'Sols intérieurs secs', 'Petits formats de carrelage', 'Travaux de rénovation'],
        features: [
            { icon: 'fa-tag', text: 'Économique' },
            { icon: 'fa-palette', text: 'Blanc / Gris' },
            { icon: 'fa-th', text: 'Tous carreaux' },
            { icon: 'fa-tools', text: 'Facile à utiliser' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '3-4 kg/m²',
            'Classe': 'C1',
            'Couleur': 'Blanc ou Gris',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'intercolle',
        name: 'INTERCOLLE®',
        category: 'colle',
        categoryLabel: 'Colle Carrelage',
        tag: 'Intermédiaire',
        shortDesc: 'Mortier-colle intermédiaire pour pose de carrelage',
        image: 'assets/products/intercolle.png',
        fiche: 'assets/fiches/intercolle.pdf',
        gradient: 'linear-gradient(135deg, #16a085, #1abc9c)',
        description: 'Colle intermédiaire de qualité pour la pose de carrelage en intérieur. Bonne accroche et facilité d\'application.',
        applications: ['Carrelage intérieur', 'Sols et murs', 'Rénovation', 'Constructions neuves'],
        features: [
            { icon: 'fa-th-large', text: 'Polyvalent' },
            { icon: 'fa-hand-holding', text: 'Bonne accroche' },
            { icon: 'fa-clock', text: 'Temps ouvert long' },
            { icon: 'fa-tools', text: 'Facile à utiliser' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '3-5 kg/m²',
            'Classe': 'C1',
            'Temps ouvert': '20 minutes',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'isocolle',
        name: 'ISOCOLLE®',
        category: 'colle',
        categoryLabel: 'Colle Isolation',
        tag: 'Isolation',
        shortDesc: 'Colle spéciale pour isolation thermique',
        image: 'assets/products/smartfix-s100.png',
        fiche: 'assets/fiches/isocolle.pdf',
        gradient: 'linear-gradient(135deg, #3498db, #2874a6)',
        description: 'Colle spéciale pour le collage et le calage des panneaux d\'isolation thermique sur supports maçonnés.',
        applications: ['Panneaux d\'isolation', 'Isolation par l\'extérieur', 'Systèmes ITE', 'Rénovation énergétique'],
        features: [
            { icon: 'fa-thermometer-half', text: 'Isolation thermique' },
            { icon: 'fa-hand-holding', text: 'Forte adhérence' },
            { icon: 'fa-leaf', text: 'Écologique' },
            { icon: 'fa-shield-alt', text: 'Longue durée' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '4-6 kg/m²',
            'Utilisation': 'Panneaux isolants',
            'Temps ouvert': '20 minutes',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'polycolle',
        name: 'POLYCOLLE®',
        category: 'colle',
        categoryLabel: 'Colle Universelle',
        tag: 'Universelle',
        shortDesc: 'Colle polyvalente haute performance multi-supports',
        image: 'assets/products/smartfix-s100.png',
        fiche: 'assets/fiches/polycolle.pdf',
        gradient: 'linear-gradient(135deg, #d35400, #e67e22)',
        description: 'Colle universelle haute performance pour tous types de supports et carrelages. Excellente polyvalence.',
        applications: ['Tous types de carrelage', 'Supports difficiles', 'Rénovation', 'Constructions neuves'],
        features: [
            { icon: 'fa-star', text: 'Multi-supports' },
            { icon: 'fa-shield-alt', text: 'Haute performance' },
            { icon: 'fa-hand-holding', text: 'Excellente accroche' },
            { icon: 'fa-tools', text: 'Facile à appliquer' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '4-6 kg/m²',
            'Classe': 'C2',
            'Temps ouvert': '30 minutes',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartproof',
        name: 'SMARTPROOF®',
        category: 'etancheite',
        categoryLabel: 'Étanchéité Liquide',
        tag: '18L',
        shortDesc: 'Étanchéité liquide pour toitures et terrasses - Seau 18L',
        image: 'assets/products/smartproof.png',
        fiche: 'assets/fiches/smartproof.pdf',
        gradient: 'linear-gradient(135deg, #1e3a5f, #2c5282)',
        description: 'SMARTPROOF® est une membrane d\'étanchéité liquide à base de polyuréthane. Application au rouleau pour une protection durable des toitures et terrasses.',
        applications: ['Toitures-terrasses', 'Balcons et coursives', 'Toitures plates', 'Rénovation d\'étanchéité'],
        features: [
            { icon: 'fa-tint', text: '100% étanche' },
            { icon: 'fa-paint-roller', text: 'Application facile' },
            { icon: 'fa-sun', text: 'Résistance UV' },
            { icon: 'fa-temperature-high', text: 'Résiste températures' }
        ],
        technical: {
            'Conditionnement': 'Seau de 18 L',
            'Consommation': '1.5 kg/m²',
            'Épaisseur': '1.5 mm',
            'Temps de séchage': '24h entre couches',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartpate-1',
        name: 'SMARTPATE® 1',
        category: 'enduit',
        categoryLabel: 'Enduit de Finition',
        tag: 'Intérieur',
        shortDesc: 'Enduit de finition en pâte prêt à l\'emploi - Intérieur',
        image: 'assets/products/smartpate-1.png',
        imageAlt: 'assets/products/smartpate-1-20kg.png',
        fiche: 'assets/fiches/smartpate-1.pdf',
        gradient: 'linear-gradient(135deg, #ecf0f1, #bdc3c7)',
        description: 'Enduit de finition en pâte prêt à l\'emploi pour lissage parfait des murs et plafonds intérieurs avant peinture.',
        applications: ['Lissage murs intérieurs', 'Lissage plafonds', 'Préparation avant peinture', 'Finition de qualité'],
        features: [
            { icon: 'fa-magic', text: 'Prêt à l\'emploi' },
            { icon: 'fa-paint-roller', text: 'Lissage parfait' },
            { icon: 'fa-clock', text: 'Séchage rapide' },
            { icon: 'fa-feather', text: 'Application facile' }
        ],
        technical: {
            'Conditionnement': 'Seau 5 kg / 20 kg',
            'Consommation': '1.5 kg/m²/mm',
            'Épaisseur': '0 à 3 mm',
            'Temps de séchage': '4-6h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartpate-2',
        name: 'SMARTPATE® 2',
        category: 'enduit',
        categoryLabel: 'Enduit de Finition',
        tag: 'Extérieur',
        shortDesc: 'Enduit de finition en pâte pour façades extérieures',
        image: 'assets/products/smartpate-2.png',
        imageAlt: 'assets/products/smartpate-2-10kg.png',
        fiche: 'assets/fiches/smartpate-2.pdf',
        gradient: 'linear-gradient(135deg, #d5dbdb, #aab7b8)',
        description: 'Enduit de finition en pâte pour finition extérieure. Résiste aux intempéries et aux UV.',
        applications: ['Façades extérieures', 'Lissage murs extérieurs', 'Préparation peinture façade', 'Rénovation extérieure'],
        features: [
            { icon: 'fa-cloud-rain', text: 'Résiste pluie' },
            { icon: 'fa-sun', text: 'Résiste UV' },
            { icon: 'fa-temperature-low', text: 'Résiste gel' },
            { icon: 'fa-magic', text: 'Prêt à l\'emploi' }
        ],
        technical: {
            'Conditionnement': 'Seau 3 kg / 10 kg',
            'Consommation': '1.6 kg/m²/mm',
            'Épaisseur': '0 à 3 mm',
            'Temps de séchage': '6-8h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartofine',
        name: 'SMARTOFINE®',
        category: 'enduit',
        categoryLabel: 'Enduit Fin',
        tag: 'Ultra-Fin',
        shortDesc: 'Enduit fin pour finition ultra-lisse',
        image: 'assets/products/smartpate-1.png',
        fiche: 'assets/fiches/smartofine.pdf',
        gradient: 'linear-gradient(135deg, #f5eef8, #d2b4de)',
        description: 'Enduit très fin pour finition ultra-lisse des murs et plafonds. Idéal pour un rendu parfait avant peinture.',
        applications: ['Finition ultra-lisse', 'Murs et plafonds', 'Avant peinture soignée', 'Retouches fines'],
        features: [
            { icon: 'fa-feather', text: 'Ultra-fin' },
            { icon: 'fa-magic', text: 'Finition parfaite' },
            { icon: 'fa-paint-roller', text: 'Prêt peinture' },
            { icon: 'fa-clock', text: 'Séchage rapide' }
        ],
        technical: {
            'Conditionnement': 'Sac ou seau',
            'Consommation': '1 kg/m²/mm',
            'Épaisseur': '0 à 2 mm',
            'Temps de séchage': '4h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartfiller-4h',
        name: 'SMARTFILLER® 4H',
        category: 'platre',
        categoryLabel: 'Joint Plâtre',
        tag: 'Prise 4H',
        shortDesc: 'Enduit pour joints de plaques de plâtre - Prise rapide 4h',
        image: 'assets/products/smartfiller-4h.png',
        imageAlt: 'assets/products/seau-smartfiller-4h.png',
        fiche: 'assets/fiches/smartfiller-4h.pdf',
        gradient: 'linear-gradient(135deg, #f4f6f7, #d5dbdb)',
        description: 'Enduit en poudre pour le traitement des joints de plaques de plâtre. Prise rapide en 4 heures pour une finition rapide.',
        applications: ['Joints plaques de plâtre', 'Rebouchage trous et fissures', 'Bande à joint', 'Finition cloisons sèches'],
        features: [
            { icon: 'fa-clock', text: 'Prise rapide 4h' },
            { icon: 'fa-magic', text: 'Lissage parfait' },
            { icon: 'fa-tools', text: 'Application facile' },
            { icon: 'fa-paint-roller', text: 'Apte peinture' }
        ],
        technical: {
            'Conditionnement': 'Sac de 20 kg',
            'Consommation': '0.6 kg/m²',
            'Temps de prise': '4 heures',
            'Couleur': 'Blanc',
            'Conservation': '9 mois'
        }
    },
    {
        id: 'smartfiller-8h',
        name: 'SMARTFILLER® 8H',
        category: 'platre',
        categoryLabel: 'Joint Plâtre',
        tag: 'Prise 8H',
        shortDesc: 'Enduit joints plâtre - Prise normale 8h pour grandes surfaces',
        image: 'assets/products/smartfiller-8h.png',
        imageAlt: 'assets/products/seau-smartfiller-8h.png',
        fiche: 'assets/fiches/smartfiller-8h.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartfiller-8h.pdf',
        gradient: 'linear-gradient(135deg, #ebedef, #cacfd2)',
        description: 'Enduit pour joints de plaques de plâtre à prise normale 8h, idéal pour les grandes surfaces nécessitant un temps de travail prolongé.',
        applications: ['Joints plaques de plâtre', 'Grandes surfaces', 'Travaux importants', 'Bande de calicot'],
        features: [
            { icon: 'fa-clock', text: 'Prise 8h' },
            { icon: 'fa-expand-arrows-alt', text: 'Grandes surfaces' },
            { icon: 'fa-magic', text: 'Finition lisse' },
            { icon: 'fa-tools', text: 'Travaillable' }
        ],
        technical: {
            'Conditionnement': 'Sac de 20 kg',
            'Consommation': '0.6 kg/m²',
            'Temps de prise': '8 heures',
            'Couleur': 'Blanc',
            'Conservation': '9 mois'
        }
    },
    {
        id: 'aquafiller-8h',
        name: 'AQUAFILLER® 8H',
        category: 'platre',
        categoryLabel: 'Joint Plâtre',
        tag: 'Hydrofuge',
        shortDesc: 'Enduit joints plâtre hydrofuge pour pièces humides',
        image: 'assets/products/aquafiller-8h.png',
        imageAlt: 'assets/products/seau-aquafiller-8h.png',
        fiche: 'assets/fiches/aquafiller-8h.pdf',
        gradient: 'linear-gradient(135deg, #d4e6f1, #a9cce3)',
        description: 'Enduit hydrofuge pour joints de plaques de plâtre hydrofuges (vertes). Spécialement formulé pour les pièces humides.',
        applications: ['Salles de bains', 'Cuisines', 'Buanderies', 'Pièces humides'],
        features: [
            { icon: 'fa-tint-slash', text: 'Hydrofuge' },
            { icon: 'fa-shower', text: 'Pièces humides' },
            { icon: 'fa-shield-alt', text: 'Anti-moisissure' },
            { icon: 'fa-clock', text: 'Prise 8h' }
        ],
        technical: {
            'Conditionnement': 'Sac de 20 kg',
            'Consommation': '0.6 kg/m²',
            'Temps de prise': '8 heures',
            'Couleur': 'Vert clair',
            'Conservation': '9 mois'
        }
    },
    {
        id: 'smartjoint',
        name: 'SMARTJOINT®',
        category: 'colle',
        categoryLabel: 'Joint Carrelage',
        tag: '3 Couleurs',
        shortDesc: 'Joint pour carrelage - Blanc, Beige et Gris',
        image: 'assets/products/smartjoint-blanc.png',
        imageAlt: 'assets/products/smartjoint-beige.png',
        imageAlt2: 'assets/products/smartjoint-gris.png',
        fiche: 'assets/fiches/smartjoint.pdf',
        gradient: 'linear-gradient(135deg, #ecf0f1, #85929e)',
        description: 'Joint pour carrelage haute qualité, résistant aux taches et à l\'humidité. Disponible en 3 coloris : blanc, beige et gris.',
        applications: ['Joints de carrelage', 'Salles de bains', 'Cuisines', 'Terrasses'],
        features: [
            { icon: 'fa-palette', text: '3 coloris' },
            { icon: 'fa-tint-slash', text: 'Hydrofuge' },
            { icon: 'fa-shield-alt', text: 'Anti-taches' },
            { icon: 'fa-magic', text: 'Facile à lisser' }
        ],
        technical: {
            'Conditionnement': 'Seau',
            'Coloris': 'Blanc / Beige / Gris',
            'Largeur joint': '2 à 8 mm',
            'Séchage': '24h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'smartrep',
        name: 'SMARTREP®',
        category: 'reparation',
        categoryLabel: 'Réparation',
        tag: 'Polyvalent',
        shortDesc: 'Mortier de réparation et rénovation tous supports',
        image: 'assets/products/smartrep.png',
        imageAlt: 'assets/products/seau-smartrep.png',
        fiche: 'assets/fiches/smartrep.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-smartrep.pdf',
        gradient: 'linear-gradient(135deg, #f39c12, #d68910)',
        description: 'Mortier de réparation polyvalent pour la rénovation de toutes surfaces : béton, maçonnerie, enduits dégradés.',
        applications: ['Réparation béton', 'Rénovation maçonnerie', 'Rebouchage gros trous', 'Restauration'],
        features: [
            { icon: 'fa-tools', text: 'Polyvalent' },
            { icon: 'fa-mountain', text: 'Haute résistance' },
            { icon: 'fa-clock', text: 'Prise rapide' },
            { icon: 'fa-thumbs-up', text: 'Excellente accroche' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg / Seau',
            'Consommation': '1.8 kg/m²/mm',
            'Épaisseur': '5 à 50 mm',
            'Temps de séchage': '24h',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'flexyrep',
        name: 'FLEXYREP®',
        category: 'reparation',
        categoryLabel: 'Réparation',
        tag: 'Pâte Flexible',
        shortDesc: 'Pâte de réparation flexible prête à l\'emploi',
        image: 'assets/products/flexyrep.png',
        fiche: 'assets/fiches/flexyrep.pdf',
        gradient: 'linear-gradient(135deg, #f1c40f, #d4ac0d)',
        description: 'Pâte de réparation flexible prête à l\'emploi pour petites réparations, fissures et trous sur tous types de supports.',
        applications: ['Petites réparations', 'Rebouchage de fissures', 'Trous de chevilles', 'Retouches'],
        features: [
            { icon: 'fa-magic', text: 'Prêt à l\'emploi' },
            { icon: 'fa-arrows-alt', text: 'Flexible' },
            { icon: 'fa-clock', text: 'Séchage rapide' },
            { icon: 'fa-tools', text: 'Facile à utiliser' }
        ],
        technical: {
            'Conditionnement': 'Seau 3 kg',
            'Consommation': 'Selon application',
            'Temps de séchage': '2-4h',
            'Couleur': 'Blanc',
            'Conservation': '18 mois'
        }
    },
    {
        id: 'tyrolien',
        name: 'TYROLIEN',
        category: 'enduit',
        categoryLabel: 'Façade Décorative',
        tag: '3 Coloris',
        shortDesc: 'Enduit décoratif tyrolien pour façades - Blanc/Beige/Gris',
        image: 'assets/products/tyrolien-blanc.png',
        imageAlt: 'assets/products/tyrolien-beige.png',
        imageAlt2: 'assets/products/tyrolien-gris.png',
        fiche: 'assets/fiches/tyrolien.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-tyrolien.pdf',
        gradient: 'linear-gradient(135deg, #a08c7d, #8b7355)',
        description: 'Enduit décoratif tyrolien projeté pour finition de façades. Disponible en plusieurs teintes : blanc, beige et gris.',
        applications: ['Façades décoratives', 'Finition extérieure', 'Rénovation façades', 'Aspect rustique'],
        features: [
            { icon: 'fa-palette', text: '3 teintes' },
            { icon: 'fa-paint-brush', text: 'Effet décoratif' },
            { icon: 'fa-cloud-sun', text: 'Résiste intempéries' },
            { icon: 'fa-spray-can', text: 'Projection' }
        ],
        technical: {
            'Conditionnement': 'Sac de 25 kg',
            'Consommation': '6-8 kg/m²',
            'Couleurs': 'Blanc / Beige / Gris',
            'Application': 'Projection ou taloche',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'ecopret-rouge',
        name: 'ECOPRET® CR',
        category: 'enduit',
        categoryLabel: 'Enduit Écologique',
        tag: 'Cachet Rouge',
        shortDesc: 'Enduit écologique à base de chaux - Cachet rouge',
        image: 'assets/products/ecopret-rouge.png',
        imageAlt: 'assets/products/seau-ecopret-rouge.png',
        fiche: 'assets/fiches/ecopret-rouge.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-ecopret-rouge.pdf',
        gradient: 'linear-gradient(135deg, #c0392b, #e74c3c)',
        badge: 'Éco',
        description: 'ECOPRET® Cachet Rouge est un enduit écologique de rebouchage à base de chaux naturelle. Respectueux de l\'environnement et de la santé.',
        applications: ['Constructions écologiques', 'Rénovation bâtiments anciens', 'Maisons en pisé/pierre', 'Intérieurs sains'],
        features: [
            { icon: 'fa-leaf', text: '100% écologique' },
            { icon: 'fa-heart', text: 'Sain pour la santé' },
            { icon: 'fa-tint', text: 'Régule humidité' },
            { icon: 'fa-recycle', text: 'Naturel' }
        ],
        technical: {
            'Conditionnement': 'Sac 25 kg / Seau',
            'Consommation': '1.5 kg/m²/mm',
            'Type': 'Rebouchage',
            'Composition': 'Chaux naturelle',
            'Conservation': '12 mois'
        }
    },
    {
        id: 'ecopret-bleu',
        name: 'ECOPRET® CB',
        category: 'enduit',
        categoryLabel: 'Enduit Écologique',
        tag: 'Cachet Bleu',
        shortDesc: 'Enduit écologique à base de chaux - Cachet bleu (finition)',
        image: 'assets/products/ecopret-bleu.png',
        imageAlt: 'assets/products/seau-ecopret-bleu.png',
        fiche: 'assets/fiches/ecopret-bleu.pdf',
        ficheAr: 'assets/fiches-ar/fiche-ar-ecopret-bleu.pdf',
        gradient: 'linear-gradient(135deg, #2980b9, #3498db)',
        badge: 'Éco',
        description: 'ECOPRET® Cachet Bleu est un enduit écologique de finition à base de chaux naturelle. Idéal pour la finition lisse après ECOPRET Cachet Rouge.',
        applications: ['Finition lisse écologique', 'Après ECOPRET CR', 'Constructions saines', 'Rénovation ancienne'],
        features: [
            { icon: 'fa-leaf', text: '100% écologique' },
            { icon: 'fa-magic', text: 'Finition lisse' },
            { icon: 'fa-tint', text: 'Régule humidité' },
            { icon: 'fa-paint-roller', text: 'Apte peinture' }
        ],
        technical: {
            'Conditionnement': 'Sac 25 kg / Seau',
            'Consommation': '1.2 kg/m²/mm',
            'Type': 'Finition',
            'Composition': 'Chaux naturelle',
            'Conservation': '12 mois'
        }
    }
];

const CATEGORIES = [
    { id: 'all', name: 'Tous les produits', icon: 'fa-th' },
    { id: 'enduit', name: 'Enduits & Finition', icon: 'fa-paint-roller' },
    { id: 'colle', name: 'Colles & Carrelage', icon: 'fa-th-large' },
    { id: 'etancheite', name: 'Étanchéité', icon: 'fa-shield-alt' },
    { id: 'platre', name: 'Joints Plâtre', icon: 'fa-square' },
    { id: 'reparation', name: 'Réparation', icon: 'fa-tools' }
];

const ARTICLES = [
    {
        id: 'team-building-hammamet',
        title: 'Retour en vidéo sur le Team Building SmartBat à Hammamet',
        date: '10 Décembre 2025',
        category: 'Événement',
        image: 'assets/blog/team-building.jpg',
        video: '6HUP7kettuU',
        excerpt: 'Découvrez en images notre superbe team building organisera dans le future à Hammamet. Une journée riche en émotions et en cohésion d\'équipe pour toute la famille SmartBat.',
        content: `
            <p>Cette année, l'équipe SMARTBAT s'est réunie à Hammamet pour un team building inoubliable. Une journée placée sous le signe du partage, du dépassement de soi et de la convivialité.</p>
            <h3>Un cadre idyllique</h3>
            <p>Hammamet, avec ses plages de sable fin et son ambiance chaleureuse, a offert le décor parfait pour cet événement annuel. Toute l'équipe, des opérateurs aux cadres dirigeants, s'est retrouvée autour d'activités fédératrices.</p>
            <h3>Des activités variées</h3>
            <p>Au programme : challenges sportifs, ateliers de cohésion, jeux d'équipe et bien sûr un déjeuner convivial face à la mer. Ces moments forts ont permis de renforcer les liens entre collègues et de célébrer ensemble nos succès de l'année.</p>
            <h3>L'esprit SMARTBAT</h3>
            <p>Plus qu'une simple journée de loisirs, ce team building incarne les valeurs qui nous animent au quotidien : engagement, esprit d'équipe et passion pour notre métier. Vivement l'année prochaine !</p>
        `
    },
    {
        id: 'histoire-smartbat',
        title: 'Découvrez l\'histoire à succès de l\'entreprise tunisienne SMARTBAT',
        date: '10 Décembre 2025',
        category: 'Entreprise',
        image: 'assets/blog/histoire-smartbat.jpg',
        video: '8vES-__5XRU',
        excerpt: 'De l\'idée à la réalisation, plongez dans l\'histoire fascinante de SMARTBAT, une entreprise tunisienne qui révolutionne le secteur des matériaux de construction.',
        content: `
            <p>Fondée en 2019, SMARTBAT est née d'une vision ambitieuse : devenir le premier fabricant tunisien de produits chimiques de construction à base de chaux. Six ans plus tard, c'est mission accomplie.</p>
            <h3>Une vision, un combat</h3>
            <p>À l'origine du projet, une conviction forte : la Tunisie a besoin de produits de construction locaux, de qualité et respectueux de l'environnement. Madame Hend Ben Himene et son équipe ont relevé le défi avec passion et détermination.</p>
            <h3>L'innovation au cœur</h3>
            <p>Implantée dans la zone industrielle de Sidi Ali Hattab à Manouba, l'usine SMARTBAT s'est dotée des équipements les plus modernes pour produire une gamme complète de produits : enduits, colles à carrelage, étanchéité, joints de plâtre et solutions de réparation.</p>
            <h3>Le succès en chiffres</h3>
            <p>Aujourd'hui, SMARTBAT distribue ses produits dans toute la Tunisie et compte des dizaines de professionnels du bâtiment parmi ses clients fidèles. Un succès qui n'est que le début d'une belle aventure.</p>
        `
    },
    {
        id: 'interview-radio-tataouine',
        title: 'L\'interview complète de Mme Hend Ben Himene sur Radio Tataouine',
        date: '10 Décembre 2025',
        category: 'Médias',
        image: 'assets/blog/interview-radio.jpg',
        video: 'ltXHR81CaiU',
        excerpt: 'Madame Hend Ben Himene, fondatrice de SMARTBAT, partage sa vision et son parcours entrepreneurial dans une interview exclusive sur Radio Tataouine.',
        content: `
            <p>Dans une interview exclusive accordée à Radio Tataouine, Madame Hend Ben Himene, fondatrice et dirigeante de SMARTBAT, est revenue sur son parcours et sa vision pour l'avenir de l'industrie tunisienne.</p>
            <h3>Un parcours inspirant</h3>
            <p>Femme d'affaires accomplie, Madame Ben Himene a su s'imposer dans un secteur traditionnellement masculin. Elle évoque sans détour les défis rencontrés et les leçons apprises au fil des années.</p>
            <h3>L'entrepreneuriat féminin en Tunisie</h3>
            <p>Au-delà de son entreprise, Madame Ben Himene s'engage activement pour promouvoir l'entrepreneuriat féminin en Tunisie. Elle est devenue un modèle pour de nombreuses jeunes femmes qui souhaitent se lancer dans les affaires.</p>
            <h3>Une vision pour l'avenir</h3>
            <p>"Notre ambition est de continuer à innover et à proposer des produits qui répondent aux besoins du marché tunisien tout en respectant l'environnement", confie-t-elle au micro de Radio Tataouine.</p>
        `
    }
];

if (typeof module !== 'undefined' && module.exports) {
    module.exports = { PRODUCTS, CATEGORIES, ARTICLES };
}
