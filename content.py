"""All text and settings of the site live in this file. Edit, then run: python3 build.py

Images are referenced by file name from the /assets folder.
"""
# ---------------------------------------------------------------- placeholders
EMAIL = "hello@yourdomain.com"          # TODO: replace with your real email
INSTAGRAM = "https://instagram.com/"    # TODO: replace with your Instagram URL
SHOP = "https://pulsatilla.shop"
NEWSLETTER_ACTION = ""                  # TODO: paste your Mailchimp / Buttondown / Substack form URL here

# ---------------------------------------------------------------- content
PROJECTS = [
    dict(
        slug="first-exhibition", title="First Exhibition", date="June 2026", type="Exhibition",
        tags=["Analogue photography", "Darkroom print"],
        short="Photographs made by hand on film and printed in the darkroom: a slow, precise process where the material and the image can't be separated.",
        body=[
            "My first exhibition, June 2026. I work with analogue photography and print in the darkroom, making each photograph by hand. It is an increasingly rare and laborious process that asks for precision and devotion.",
            "I love the integrity of it: the material process is inseparable from the final image. I'm drawn to anything that asks for patience, presence and direct contact with the medium.",
        ],
        images=["darkroom.jpg", "film-contactsheet.jpg", "italy-hilltown.jpg", "persimmon-tree.jpg"],
        landing=["film-contactsheet.jpg", "darkroom.jpg", "italy-hilltown.jpg"],
    ),
    dict(
        slug="pulsatilla", title="Pulsatilla", date="Spring 2026", type="Fashion",
        tags=["Design", "Pattern", "Dye", "Styling"],
        short="A handmade slow fashion label: fluid skirts and dresses made from second-hand cloth, hand-dyed and sewn one at a time.",
        body=[
            "Pulsatilla is the name I gave to my first series of experiments and designs: clothes that sit somewhere between a garment and a piece of art. My interest in art history, museums and anthropology became part of the process as I developed my first patterns, working through silhouette, fabric, colour and technique until the pieces began to speak one visual language.",
            "The aim was fluid garments, skirts that hold the connection between femininity, nature and art. I looked to flowers, to women, to traditional dress and to the silhouettes of the past, and I wanted to recreate the feeling of wearing my first handmade skirt, knowing it is entirely one of a kind.",
            "Every piece follows the same path, from a pattern taken from a skirt that already exists to a photograph of the finished garment. Fabric comes from a local market, dyes are tested on small samples first, and what is left over becomes an accessory.",
        ],
        steps=[
            "Develop a pattern from an existing skirt",
            "Choose the fabric at a local market",
            "Test dyes and treatments on small samples",
            "Dye or bleach the fabric",
            "Cut the pattern",
            "Assemble and sew",
            "Turn the leftover fabric into an accessory",
            "Photograph the finished piece",
        ],
        images=["pink-skirts-rocks.jpg", "gold-dress-bush1.jpg", "gold-dress-tree.jpg", "pink-skirts-portrait.jpg", "skirt-idea-1.jpg", "skirt-idea-3.jpg", "skirt-idea-4.jpg", "pattern-flatlay.jpg"],
        landing=["gold-dress-bush1.jpg", "pink-skirts-rocks.jpg", "gold-dress-tree.jpg"],
        shop=True,
    ),
    dict(
        slug="chiang-mai", title="Chiang Mai, making together", date="2025", type="Craft research",
        tags=["Pattern making", "Dyeing", "Industrial sewing"],
        short="Four women, a small countryside studio and a shared language of making: the place where Pulsatilla pieces were sewn for the first time on industrial machines.",
        body=[
            "While exploring a fabric market in Chiang Mai, looking for somewhere to sew, I was introduced to a woman who ran a small, women-led sewing studio in the countryside. Four women worked there. They invited me in, and I spent time with them learning their methods, making patterns, dyeing fabric and sewing my own designs on industrial machines for the first time. Together we made several Pulsatilla pieces from fabric I had found at the local market.",
            "We barely shared a language, but we shared the language of making. I was struck by their skill, the care they gave the work and the intimacy of such a small production space. It left me wanting to understand how ethical, circular, human-scale production could become part of my own future practice.",
            "I have never travelled to see the sights. I travel for culture, heritage, identity and craft. In Thailand I watched techniques, colours and motifs carry a culture through generations, and met people who hold craft knowledge deeply tied to place. It strengthened my wish to learn about, respect and support those traditions through my work.",
        ],
        images=["chiangmai-weaving.jpg", "chiangmai-studio1.jpg", "chiangmai-fabricmarket.jpg", "chiangmai-street.jpg", "museum-textile1.jpg", "embroidery-om.jpg"],
        landing=["chiangmai-weaving.jpg", "chiangmai-fabricmarket.jpg", "embroidery-om.jpg"],
    ),
    dict(
        slug="textile-experiments", title="Textile Experiments", date="Ongoing", type="Practice",
        tags=["Eco-print", "Bleaching", "Painting on cloth"],
        short="Dyeing, bleaching, painting and printing with leaves: the tests behind every colour.",
        body=[
            "Many of my processes and results in textile treatment and dyeing have grown out of creative experimentation: bleaching different fabrics, painting on cloth to test patterns, eco-printing with leaves and flowers, and trying motifs inspired by nature on canvas skirts.",
            "My sketchbook is where it all starts, a mix of drawings, colour swatches and notes on what worked and what didn't.",
        ],
        images=["ecoprint-scarf.jpg", "ecoprint-leaves.jpg", "dye-orange1.jpg", "dyed-fabric-hanging.jpg", "sketchbook-page.jpg", "pattern-cutting.jpg"],
        landing=["ecoprint-scarf.jpg", "ecoprint-leaves.jpg", "dye-orange1.jpg"],
    ),
    dict(
        slug="film", title="Golden Memories, Pacificamente Abandonado, The Ways We Give", date="Ongoing", type="Film",
        tags=["Videography", "Observation"],
        short="Short films that begin with looking: nature, cultures, texture and the small gestures of a day.",
        body=[
            "My videography begins with observation. Nature, cultures, textures and everyday gestures become visual material. Through the image I like to capture atmosphere, document process and tell how an idea evolves, from research to its realisation.",
            "Three films so far: Golden Memories, Pacificamente Abandonado and The Ways We Give.",
        ],
        images=["film-still-desert.jpg", "clothesline-closing.jpg", "wearing-goldtop.jpg"],
        landing=["film-still-desert.jpg", "clothesline-closing.jpg"],
    ),
    dict(
        slug="upcycling-berlin", title="Upcycling in Berlin", date="Earlier", type="Upcycling",
        tags=["Second hand", "Alteration", "Vintage cloth"],
        short="Where it began: second-hand clothes and vintage cloth from Berlin, altered until they fit my body and my days.",
        body=[
            "I started by altering second-hand garments and vintage fabrics I found in Berlin's second-hand culture, changing them to fit my body and the way I dress. I wasn't looking for something new. I was looking for new possibilities in something that already existed.",
            "One day I turned an old cotton dress into a skirt and carried it with me on my travels. Wearing something I had made myself made me feel more like myself than almost anything I had worn before. I wanted to create more pieces from that feeling, and they became my first design project.",
            "A sewing course in school, then my own machine, then upcycling, then the transformation of whole garments: skinny jeans cut into flares, tablecloths turned into skirts.",
        ],
        images=["red-skirt-detail.jpg", "vintage-fabric1.jpg", "vintage-fabric2.jpg", "sewing-machine.jpg", "sewing-detail.jpg"],
        landing=["red-skirt-detail.jpg", "sewing-machine.jpg", "vintage-fabric1.jpg"],
    ),
]

LIFESTYLE = ["wearing-goldtop.jpg", "persimmon-tree.jpg", "italy-hilltown.jpg", "flatlay-tools.jpg", "ecoprint-leaves.jpg"]
GALLERY = ["gold-dress-bush2.jpg", "persimmon-tree.jpg", "pink-skirts-walking.jpg", "dyed-fabric-hanging.jpg", "italy-hilltown.jpg",
           "flatlay-tools.jpg", "chiangmai-weaving.jpg", "wearing-goldtop.jpg", "ecoprint-leaves.jpg", "darkroom.jpg",
           "gold-dress-tree.jpg", "film-contactsheet.jpg", "chiangmai-fabricmarket.jpg", "pink-skirts-portrait.jpg",
           "embroidery-om.jpg", "ecoprint-scarf.jpg", "red-skirt-detail.jpg", "museum-textile1.jpg"]
SKETCHES = ["sketchbook-designs.jpg", "watercolour-plants.jpg", "skirt-idea-1.jpg", "sketchbook-page.jpg", "skirt-idea-3.jpg", "skirt-idea-4.jpg", "pattern-flatlay.jpg", "pattern-cutting.jpg"]

STATEMENT = ("Paula Dreger is an artist and designer based in Berlin and the founder of Pulsatilla. "
             "She makes clothes, photographs and films from what already exists: second-hand cloth, "
             "slow light and the hands of the people she meets.")

LIFESTYLE_LINE = ("For people who notice the light on a piece of cloth, the hands behind a seam, "
                  "and the slow way a thing becomes itself.")

WRITING = [
    ("Ongoing", "Textile journal", "A travel diary of the world of cloth, documenting the process.",
     ["I keep a diary of my journey through the world of textiles. Colour swatches, drawings, notes from markets and studios, and what each place taught me about how clothes are made and why."]),
    ("Note", "The skirt that changed something", "An old cotton dress, a skirt, and a feeling I wanted to keep.",
     ["One day I turned an old cotton dress into a skirt. I carried it with me on my travels, and something clicked. Wearing something I had made myself made me feel more like myself than many of the clothes I had worn before.",
      "I wanted to create more pieces from that feeling, exploring different designs, fabrics and techniques, and bringing them together in my first design projects."]),
    ("2025", "Chiang Mai, making together", "We barely shared a language, but we shared the language of making.",
     ["While exploring a fabric market in Chiang Mai, looking for somewhere to sew, I was introduced to a woman who ran a small women-led sewing studio in the countryside.",
      "We barely shared a language, but we shared the language of making. It made me want to understand how ethical, circular, human-scale production could become part of my future work."]),
    ("Note", "Questions I still carry", "Materials, craft, circularity, people and place.",
     ["Where do materials come from, who makes them, and what knowledge do they carry? How can I hold hand-experimentation together with professional production?",
      "What can contemporary design learn from traditional technique and inherited knowledge? How can sustainability guide the whole process, from the first cut to the last scrap? How can a designer build honest, respectful relationships with artisans and producers?"]),
]

LIBRARY = [
    ("Read", "Joel Vili", "“When we immerse ourselves with our craft it takes on our essence; we are it and it is I.”"),
    ("Read", "Giorgio Armani", "“Style is having the courage of your choices, and also the courage to say no. It is taste and culture.”"),
    ("Visit", "Museum of Makers, Chiang Mai", "Textiles, embroidery and the stories carried in them. Where the idea of craft as inherited knowledge became real for me."),
    ("Visit", "Berlin's second-hand markets", "Where I find vintage cloth, tablecloths and old dresses that become something new."),
    ("Use", "Dyeing and bleaching", "Colour worked into cloth by hand, always tested on small samples before the real fabric."),
    ("Use", "Eco-printing", "Pressing leaves and flowers into cloth, so the garden prints itself."),
    ("Use", "Pattern from an existing skirt", "My way in. Start with a shape that already fits and change it."),
    ("Use", "The industrial sewing machine", "First learned in a small studio in the countryside outside Chiang Mai."),
]

ABOUT_PARAS = [
    "Pulsatilla is a handmade slow fashion label and the first body of work I have made as a designer. It began with a single skirt, cut from an old cotton dress and carried through my travels, and with the feeling of wearing something I had made myself.",
    "It is made from what already exists: second-hand cloth, tablecloths, remnants. Fabric is found at local markets, dyes are tested on small samples, colour is worked into the cloth by hand, and what is left over becomes an accessory.",
    "I'm drawn to garments, to feeling and texture, but most of all to the relationship between a piece of clothing and the person who wears it. I care about everything behind it too: the story, the hands, the ideas, the materials and the steps that brought it into being. For me, every piece is the result of all those connections woven together.",
    "Your life is your artwork. You are the artist.",
]

INFO_PARAS = [
    "Paula Dreger is an artist and designer based in Berlin. Her work moves between clothing, textile, analogue photography, film and creative direction, held together by a single conviction: that what is made by hand carries the person and the place it came from.",
    "She grew up making things: collecting shells and turning them into jewellery, crocheting, painting with whatever she could find. A first sewing course at school, then a machine of her own, then second-hand clothes altered to fit her body. Learning by doing, getting it wrong, trying again.",
    "Pulsatilla is her handmade slow fashion label, built from second-hand and vintage cloth, hand-dyed colour and patterns taken from garments that already exist. She travels for culture, heritage and craft, and goes looking for the people who keep it alive. In 2025 that led to a small women-led sewing studio outside Chiang Mai.",
    "She works in the darkroom, on film and in the sketchbook, and develops concepts, visual ideas and settings where a garment can show up as itself. Her first exhibition took place in June 2026.",
]


# ---------------------------------------------------------------- restructure (Pulsatilla vs personal)
STEPS = next(p for p in PROJECTS if p["slug"] == "pulsatilla")["steps"]
PARKED = [p for p in PROJECTS if p["slug"] in ("first-exhibition", "film")]   # saved for the personal site
PROJECTS = [p for p in PROJECTS if p["slug"] not in ("first-exhibition", "film")]
for p in PROJECTS:
    if p["slug"] == "pulsatilla":
        p.clear()
        p.update(dict(
            slug="australia-shoots", title="Photo shoots in Australia", date="Spring 2026", type="Photo shoot",
            tags=["Pulsatilla first samples", "Styling", "Photography"],
            short="The first Pulsatilla samples, worn by incredible women and photographed in incredible nature.",
            body=[
                "Spring 2026. The first Pulsatilla samples went out into the world: skirts and dresses worn by friends and sisters, photographed in the Australian landscape.",
                "I wanted the clothes to be seen the way they are meant to live: moving in the wind, in real light, on the people who wear them. Incredible women, incredible nature.",
                "Photographing the finished piece is the last step of every Pulsatilla garment, and the moment a pattern, a dye and a fabric turn into someone wearing something.",
            ],
            images=["pink-skirts-rocks.jpg", "gold-dress-bush1.jpg", "gold-dress-tree.jpg", "pink-skirts-portrait.jpg", "pink-skirts-walking.jpg", "gold-dress-bush2.jpg", "pink-skirts-sideways.jpg"],
            landing=["gold-dress-bush1.jpg", "pink-skirts-rocks.jpg", "gold-dress-tree.jpg"],
            shop=True,
        ))
    elif p["slug"] == "chiang-mai":
        p["date"] = "2025 to early 2026"
        p["images"] = ["chiangmai-weaving.jpg", "chiangmai-studio1.jpg", "chiangmai-fabricmarket.jpg", "chiangmai-street.jpg", "museum-textile1.jpg"]
        p["landing"] = ["chiangmai-weaving.jpg", "chiangmai-fabricmarket.jpg", "chiangmai-studio1.jpg"]
    elif p["slug"] == "upcycling-berlin":
        p["images"] = ["red-skirt-detail.jpg", "vintage-fabric2.jpg", "sewing-machine.jpg", "sewing-detail.jpg"]
        p["landing"] = ["red-skirt-detail.jpg", "sewing-machine.jpg"]
GALLERY += ["film-still-desert.jpg", "clothesline-closing.jpg"]

