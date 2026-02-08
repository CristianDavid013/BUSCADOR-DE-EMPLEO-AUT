import argparse
import sys
import json

def generate_post(topic, language, platform):
    """Generates a structured post template."""
    
    # Templates simples basados en reglas gramaticales y estilo profesional
    templates = {
        "LinkedIn": {
            "Inglés": f"🚀 Exciting news about {topic}!\n\nI've been exploring how {topic} is changing the game in the tech industry. As a Junior Web Developer and Tech Support Specialist, I find this fascinating.\n\nKey takeaways:\n- Point 1\n- Point 2\n\nWhat are your thoughts? #Tech #WebDev #{topic.replace(' ', '')}",
            "Español": f"🚀 ¡Noticias emocionantes sobre {topic}!\n\nHe estado explorando cómo {topic} está cambiando el juego en la industria tecnológica. Como Desarrollador Web Junior y Especialista en Soporte, esto me parece fascinante.\n\nPuntos clave:\n- Punto 1\n- Punto 2\n\n¿Qué opinan al respecto? #Tecnología #DesarrolloWeb #{topic.replace(' ', '')}",
            "Portugués": f"🚀 Novidades emocionantes sobre {topic}!\n\nTenho explorado como {topic} está mudando o jogo na indústria de tecnologia. Como Desenvolvedor Web Júnior e Especialista em Suporte, acho isso fascinante.\n\nPrincipais pontos:\n- Ponto 1\n- Ponto 2\n\nQual a sua opinião? #Tecnologia #WebDev #{topic.replace(' ', '')}"
        },
        "Twitter": {
            "Inglés": f"Just diving into {topic}. It's amazing how fast things allow us to build better tools. 👨‍💻 #{topic.replace(' ', '')} #BuildInPublic",
            "Español": f"Adentrándome en {topic}. Es increíble cómo nos permite construir mejores herramientas. 👨‍💻 #{topic.replace(' ', '')} #ConstruyendoEnPublico",
        }
    }
    
    # Default fallback
    content = templates.get(platform, templates["LinkedIn"]).get(language, templates["LinkedIn"]["Inglés"])
    
    image_prompt = f"A futuristic, professional illustration representing '{topic}' in a high-tech office environment, style of minimal vector art, vibrant blue and purple neon colors."

    result = {
        "topic": topic,
        "language": language,
        "platform": platform,
        "generated_content": content,
        "image_prompt": image_prompt
    }
    
    print(json.dumps(result, indent=4, ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser(description="Content Generator Skill")
    parser.add_argument('--topic', required=True, help="Topic of the content")
    parser.add_argument('--language', required=True, choices=['Inglés', 'Español', 'Portugués'], help="Target language")
    parser.add_argument('--platform', required=True, choices=['LinkedIn', 'Twitter', 'Blog'], help="Target platform")

    args = parser.parse_args()
    
    generate_post(args.topic, args.language, args.platform)

if __name__ == "__main__":
    main()
