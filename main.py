from dotenv import load_dotenv
import base64
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from pydantic import BaseModel
from typing import cast
import pandas as pd
import os
from tabulate import tabulate
from different_rows import different_rows
load_dotenv()



img_paths = os.listdir('./images/')

def img_to_base64(img_path):
    with open(img_path,"rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

model_provider = 'google_genai'

llm_dumb = init_chat_model(model='gemini-2.5-flash', model_provider=model_provider, temperature=0.6)

class information(BaseModel):
    Sl_No:int
    Name:str
    Fathers_name:str
    Mothers_name:str
    Present_position:str
    Year_of_passing_BA_Hons:int
    Year_of_passing_MA:int
    Email:str
    Phone:int
    Address:str
    Number_of_Guests:int

structured_llm = llm_dumb.with_structured_output(information)

def img_extractor(img_path):
    message=HumanMessage(
        content=[
        {'type':'text', 
         'text':'This is a form of an alumni. Extract the SL, Name, Designation, Year of passings, Email, Phone number, and the number of guests. put NA if the information is not there, or unreadable.'},
        {'type':'image',
         'source_type':'base64',
         'data': img_to_base64(img_path),
         'mime_type': 'image/png'
        }
    ]
    )
    response = cast( information, structured_llm.invoke([message]))
    response_dict = response.model_dump()
    response_dict['img_path']=img_path
    return response_dict


def handle_data() : 
    img_extractor_outputs = []
    n = len(img_paths)
    i = 1
    for p in img_paths:
        img_path= './images/'+p
        img_extractor_outputs.append(img_extractor(img_path))

        print(f"{i}/{n}({round(100*i/n)}%) images parsed")
        i+=1


    output = pd.DataFrame(img_extractor_outputs)

    column_renames = {
        'Sl_No': 'SL No.',
        'Year_of_passing_BA_Hons': 'BA Honours',
        'Year_of_passing_MA': 'MA',
        'Number_of_Guests': 'Guests',
        'Present_position':'Designation'
    }
    output['Phone'] = '+880'+output['Phone'].map(str)
    output.rename(columns=column_renames, inplace=True)
    output.drop(['Fathers_name', 'Mothers_name'],axis=1,inplace=True)

    return(output)


if __name__=='__main__':
    outputs = []
    for i in range(3):
        print(f'iteration {i+1}')
        outputs.append(handle_data())

    for i,o in enumerate(outputs):
        o.to_csv(f"./o{i}.csv")
    print('Parsing Done!')
    import differentiator
