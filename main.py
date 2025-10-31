import requests
from bs4 import BeautifulSoup

#requête GET
#r = requests.get('https://google.com')

#print("r est de type:",type(r),"de statut ",r.status_code, "et le texte est: ",r.text)
print("-----*********************************************-----------")
print("-----*********************************************-----------")

r = requests.get('https://www.goafricaonline.com/bj/emploi')
webpage_html = r.text

#Initialise l'objet 
soup = BeautifulSoup(webpage_html,"lxml")
#soup = BeautifulSoup(webpage_html,"html.parser")

#prettify() permet d'afficher le cobtenu de la page d'une manière plus présentable

#print(soup.prettify())  

#On peut récupérer une balise avec l'objet BeautifulSoup
#soup.balise.text ou attribut / soup.find('balise',{"class":"nom_classe"}).text
print("Le titre est ",soup.title.text)  
#print("Le titre est ",soup.title.string)  

#récupère la balise i ayant l'attribut name=contract
job = soup.findAll('div',{"class":"grid grid-header gap-2 svelte-4dndt0"})
#job = soup.find('div',class='card-job-detail')

josb1 = job[0]

#remonte au texte de son arrière grand parent
for job_title in job:
    print("Contrat est : ",job_title.a.text)
    
#print("Job1: ",josb1.prettify())   

Ste = soup.findAll('div',{"class":"font-bold text-16/[20.82px] text-gray-800"})  

for job_Ste in Ste:
    print("Ste ddeur est : ",job_Ste.text) 
    
    
desc_jobs = soup.findAll('p',{"class":"text-14/[20px] text-gray-650 font-normal line-clamp-[9] t:line-clamp-4 overflow-wrap-anywhere"})  


for desc in desc_jobs:
    print("description : ",desc.text)     
    
print(job.__len__(),Ste.__len__(),desc_jobs.__len__())   

nb = range(0,29) 
Jobliste = []
for i in nb: 
    Jobliste.append([job[i],Ste[i],desc_jobs[i]])
    
#print(Jobliste)    