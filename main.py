import requests
import csv
import time

import sys #pour gérer les arguments
import os #Pour accéder aux variabls d'environnement ou système
import smtplib
from email.message import EmailMessage


from bs4 import BeautifulSoup
from selenium import webdriver

def get_webpage_html(url:str)->str: 
    """
    Envoie une reqête http get à l'url,
    récupère le contenu textuel de la réponse,
    et le retourne en chaîne de caractères
    Args:
        url (str): l' url dont le contenu veut être récupéré
    Returns:
        str: Le contenu textuel de la requête http
    """
    #Type GET request
    response = requests.get(url)
    webpage_html = response.text
    
    return webpage_html
        
def get_tags_text(soup:BeautifulSoup,tag:str,attribute:str,attribute_value:str)->str:
    """
    Extrait du contenu de la soupe de m'url,
    le texte de la balise (tag) indiquée,
    et dont le nom de classe est renseigné

    Args:
        soup (BeautifulSoup): _description_
        tag (str): Balise recherchée
        attribute (str): Atribut de la balise dont la valeur est recherchée
        class_string (str): valeur recherchée

    Returns:
        str: le résultat sous forme de chaine de caractères
    """
    
    try :
        resultat= soup.find_all(tag,{attribute:attribute_value}) 
    except AttributeError:
        resultat=''   
    return resultat

def get_job_list(offer_link:str):
    """_summary_

    Args:
        offer_link (str): Lien à scraper

    Returns:
        job_title: liste des emplois
        ste: liste des sociétés demandeuses
        desc_job: Description des jobs
    """
    webpage_html = get_webpage_html(offer_link)
    soup = BeautifulSoup(webpage_html,"lxml")
    jobs = get_tags_text(soup,'div',"class","grid grid-header gap-2 svelte-4dndt0")
    job_title = [job.text for job in jobs] 
    stes = get_tags_text(soup,'div',"class","font-bold text-16/[20.82px] text-gray-800")
    ste = [st.text for st in stes]
    desc_jobs = get_tags_text(soup,'p',"class","text-14/[20px] text-gray-650 font-normal line-clamp-[9] t:line-clamp-4 overflow-wrap-anywhere")  
    desc_job = [dj.text for dj in desc_jobs]
    
    return job_title,ste,desc_job
    
def scrape_data_from_job_offer(offer_link:str,jobs_file:str):
    """
    Cette fonction va récupérer les offres d'emplois sur un site internet,
    et les enregistrer dans un fichier csv    

    Args:
        offer_link (str): lien du site d'offre d'emploi à explorer
        jobs_file (str): Nom du fichier csv à générer
    """    
    columns_name = ['job_title','company','description']    
    jobs, cpnies, job_desc = get_job_list(offer_link)
    
    nb = range(0,jobs.__len__()) 
    #columns_name = ['job_title','company','description']
    with open(jobs_file,'w',encoding='utf-8',newline='') as csv_file: 
        writer = csv.writer(csv_file)
        writer.writerow(columns_name)  
        for i in nb: 
            Job_list=[str(jobs[i]),str(cpnies[i]),str(job_desc[i])]
            if csv_file.tell()==0: #tell() permet de retourner la position actuelle du curseur dans le fichier
                writer.writerow(columns_name)         
            writer.writerow(Job_list)
    
#scrape_data_from_job_offer('https://www.goafricaonline.com/bj/emploi','exemple1')
#scrape_data_from_job_offer('https://www.goafricaonline.com/bj/emploi','exemple2')
#scrape_data_from_job_offer('https://www.goafricaonline.com/bj/emploi','exemple')


def get_dynamic_page_content(target_url:str)->str:
    """
    Obtient le contenu de la page dynamique en utilisant
    le paquet selenium et chromwebdriver

    Args:
        target_url (str): Url de la page dynamique

    Returns:
        str: le contenu de la page en tant que chaîne de caractères
    """
    
    #Initialisation du driver
    driver = webdriver.Chrome()

    #Accéder à l'url
    driver.get(target_url)
    time.sleep(5)

    #Enregistrer le contenu de la page
    page_content = driver.page_source

    #Ferme le navigateur
    driver.quit()
    
    return page_content

#Obtenir le contenu d'une page dynamique
search_page_content = get_dynamic_page_content('https://ylomi.bj/emploi-benin')

soup = BeautifulSoup(search_page_content,"lxml")
lst_jobs = get_tags_text(soup,'div','class','text-md font-bold')
''' 
jobs = [j.text for j in lst_jobs]
for j in jobs:
    print("Job: ",j) 


desc_jobs = get_tags_text(soup,'div','class','text-base line-clamp-3 text-gray-600 mt-1')
'''

def send_mail_with_file(dest_email:str,file_path:str,keywords:str):
    """
    Envoie le mail avec le fichier attaché

    Args:
        dest_email (str): Email du destinataire
        file_path (str): Chemin du fichier
        keywords (str): Une description
    Returns:
        None
    """
    
    msg = create_email_message(dest_email,keywords)
    msg = attach_file_to_message(msg,file_path)
    send_mail(msg)


def create_email_message(dest_email:str,keywords:str):
    message = EmailMessage() #print(message.as_string()) affiche le contenu du mail
    message['From'] = os.environ['EMAIL_USER'] #"vrichmir@gmail.com"
    message['To'] = os.environ['EMAIL_USER'] #"vrichmir@gmail.com"
    message['Subject'] ="Nouvelles offres d'emploi"
    message.set_content(f"Message de mail des nouvelles concernant {keywords}")
    return message

def attach_file_to_message(msg:EmailMessage,file_path:str)->EmailMessage:
    #Lecture du fichier
    with open(file_path,'rb') as f:
        job_offer_data = f.read()
    #Joindre le fichier   --> msg.add_attachment(content, maintype="application", subtype="jpg", filename="image-tested.jpg")
    msg.add_attachment(job_offer_data,maintype="text", subtype="csv", filename=file_path)
    return msg

def send_mail(msg:EmailMessage)->None:
    #print(message.as_string())
    with smtplib.SMTP('smtp.gmail.com',587) as smtp:
        #Port 465 pour une connexion sécurisée SSl
        #Port 587 pour une connexion sécurisée TLS
        #gkrt kihq reur lqat
        smtp.starttls() 
        smtp.login(os.environ['EMAIL_USER'],os.environ['EMAIL_PASSWORD'] ) #le password est défini dans les applis de google
        smtp.send_message(msg)

def read_arg_keyword():
    """
    Récupère le nom passé en paramètre
    """
    try:
        keywords = sys.argv[1].lower()
    except:
        print('Veuillez renseigner le mot clé servant à la création du fichier. Ex: main.py "Developpeur python"')
        sys.exit()
    return keywords
keywords = read_arg_keyword()
csv_path = f"job_offer_{keywords.replace(' ','_')}.csv"


scrape_data_from_job_offer('https://www.goafricaonline.com/bj/emploi',csv_path)
send_mail_with_file(os.environ['EMAIL_USER'],csv_path,keywords)