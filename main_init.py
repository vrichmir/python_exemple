import requests
import csv
from bs4 import BeautifulSoup
    
#requête GET
#r = requests.get('https://google.com')

#print("r est de type:",type(r),"de statut ",r.status_code, "et le texte est: ",r.text)

website_link = 'https://www.goafricaonline.com/bj/emploi'
r = requests.get(website_link)
webpage_html = r.text

#Initialise l'objet au format BeautifulSoup avec le parser lxml
soup = BeautifulSoup(webpage_html,"lxml")
#soup = BeautifulSoup(webpage_html,"html.parser")

#prettify() permet d'afficher le cobtenu de la page d'une manière plus présentable

#print(soup.prettify())  

#On peut récupérer le texte d'une balise avec l'objet BeautifulSoup
#soup.balise.text ou attribut / soup.find('balise',{"class":"nom_classe"}).text
#print("Le titre est ",soup.title.text)  
#print("Le titre est ",soup.title.string)  

#récupère la balise i ayant l'attribut name=contract
jobs = soup.findAll('div',{"class":"grid grid-header gap-2 svelte-4dndt0"})
#job = soup.find('div',class='card-job-detail')

job_title = [job.text for job in jobs] 
#.parent remonte au texte de son arrière grand parent
print("--------------------------LISTE DES JOBS------------------------------------")
for job in job_title:
    print("Contrat est : ",job)  
    
stes = soup.findAll('div',{"class":"font-bold text-16/[20.82px] text-gray-800"})
ste = [st.text for st in stes]
for job_Ste in ste:
    print("Ste ddeur est : ",job_Ste)   
    
desc_jobs = soup.findAll('p',{"class":"text-14/[20px] text-gray-650 font-normal line-clamp-[9] t:line-clamp-4 overflow-wrap-anywhere"})  
desc_job = [dj.text for dj in desc_jobs]
print(desc_jobs.__len__())  
''' for desc in desc_job:
    print("description : ",desc)   ''' 
    
#print(job.__len__(),Ste.__len__(),desc_jobs.__len__())   

nb = range(0,desc_jobs.__len__()) 
#print([job[0],Ste[0],desc_jobs[0]])
columns_name = ['job_title','company','description']

with open('job_offer','a',encoding='utf-8',newline='') as csv_file: 
    writer = csv.writer(csv_file)
    writer.writerow(columns_name)  
    for i in nb: 
        Job_list=[str(job_title[i]),str(ste[i]),str(desc_job[i])]
        if csv_file.tell()==0: #tell() permet de retourner la position actuelle du curseur dans le fichier
            writer.writerow(columns_name)         
        writer.writerow(Job_list)