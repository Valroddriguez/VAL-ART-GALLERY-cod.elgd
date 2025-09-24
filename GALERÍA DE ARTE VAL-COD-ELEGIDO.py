import flet as ft

def main(page: ft.Page):
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = "#A8B5A2"  # Fondo gris verdoso

    pinturas = [
        {
            "titulo": "Mona Lisa",
            "descripcion": "Leonardo da Vinci (1503-1506). Pintura renacentista famosa por la misteriosa sonrisa.",
            "imagen": "https://render.fineartamerica.com/images/rendered/default/poster/8/10/break/images/artworkimages/medium/2/digital-restored-edition-mona-lisa-leonardo-da-vinci.jpg"
        },
        {
            "titulo": "Marilyn Diptych",
            "descripcion": "Andy Warhol (1962). Obra pop art que explora la fama y la fugacidad de la vida.",
            "imagen": "https://m.media-amazon.com/images/I/714jlOOKCHS.jpg"
        },
        {
            "titulo": "Las dos Fridas",
            "descripcion": "Frida Kahlo (1939). Representa dos versiones de sí misma reflejando identidad y sufrimiento.",
            "imagen": "https://th.bing.com/th/id/R.af812b5e0d6b209bd0c704ad168d21ae?rik=NdjotbDXpDTORQ&riu=http%3a%2f%2flainterpretaciondelarte.weebly.com%2fuploads%2f3%2f8%2f6%2f2%2f38625451%2f747679335.jpg&ehk=xWlvqYCijkfxQZIpoHAAkjm5%2flvk5THxAkp6SUOfnTE%3d&risl=&pid=ImgRaw&r=0"
        },
        {
            "titulo": "La noche estrellada",
            "descripcion": "Vincent van Gogh (1889). Cielo nocturno lleno de movimiento y emoción.",
            "imagen": "https://i.pinimg.com/originals/d6/2a/b9/d62ab9ab57abeb56bb7d2d799fb27167.jpg"
        },
        {
            "titulo": "El grito",
            "descripcion": "Edvard Munch (1893). Expresa la angustia y ansiedad existencial del ser humano.",
            "imagen": "https://4.bp.blogspot.com/-OotbODCuqrU/We-81-3EVJI/AAAAAAAAG_I/v17_myNmZGMmRLB40f6HYoVkt6M_OaoMQCLcBGAs/s1600/El%2Bgrito.jpg"
        },
        {
            "titulo": "La persistencia de la memoria",
            "descripcion": "Salvador Dalí (1931). Conocida por los relojes derretidos que simbolizan la relatividad del tiempo.",
            "imagen": "https://2.bp.blogspot.com/-rv2ymTDRYcc/VqgKlvSNmNI/AAAAAAAACDw/4OxhZ9dTV8s/s1600/EL%2BTIEMPO%2BDALI.jpg"
        },
        {
            "titulo": "La joven de la perla",
            "descripcion": "Johannes Vermeer (1665). Retrato famoso por la mirada de la modelo y su perla.",
            "imagen": "https://www.pinturayartistas.com/wordpress/wp-content/uploads/2017/12/pintura-la-joven-de-la-perla.jpg"
        },
        {
            "titulo": "La creación de Adán",
            "descripcion": "La Creación de Adán, Miguel Ángel, (1511).Dios da vida a Adán con un toque de su mano, simbolizando la conexión entre lo divino y lo humano.",
            "imagen": "https://live.staticflickr.com/1649/25675857442_94e6889468_b.jpg"
        },
        {
            "titulo": "El nacimiento de Venus",
            "descripcion": "Sandro Botticelli (1484-1486). Representa a la diosa Venus emergiendo del mar.",
            "imagen": "https://i.etsystatic.com/16394533/r/il/53887d/2937728163/il_1140xN.2937728163_3hw0.jpg"
        },
        {
            "titulo": "La última cena",
            "descripcion": "Leonardo da Vinci (1495-1498). Representa el momento en que Jesús anuncia la traición de uno de sus apóstoles.",
            "imagen": "https://upload.wikimedia.org/wikipedia/commons/4/4b/%C3%9Altima_Cena_-_Da_Vinci_5.jpg"
        },
    ]

    for pintura in pinturas:
        page.add(
            ft.Card(
                content=ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(pintura["titulo"], size=20, weight="bold"),
                            ft.Image(src=pintura["imagen"], width=300, height=300, fit="contain"),
                            ft.Text(pintura["descripcion"]),
                        ]
                    ),
                    padding=20,
                    bgcolor="#FFFFFF",
                    border_radius=10,
                    alignment=ft.alignment.center
                ),
                margin=10,
                elevation=5,
            )
        )

ft.app(target=main)
