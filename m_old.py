import base64
import streamlit as st
from streamlit_option_menu import option_menu
import contact,account,about,insights
st.set_page_config(
        page_title="IPL-Data Insights(2008-22)", ##visible at  in a web browser.
        layout="wide", ##making it easier for users to see more content at once without having to scroll horizontally too much.

)

class MultiApp:
    def __init__(self):
        self.apps = []

    def add_app(self, title, func):

        self.apps.append({
            "title": title,
            "function": func
        })

    def run():
        with st.sidebar:        
            app = option_menu(
                menu_title='IPL-Data Insights(2008-22)',
                options=['Account','Data-Insights','contact','about'],
                icons=['person-circle','bi bi-search','bi bi-envelope-fill','info-circle-fill'],
                menu_icon='bi bi-trophy-fill',
                default_index=1,
                styles={
                        "container": {"padding": "5!important","background-color":'black'},
                        "icon": {"color": "white", "font-size": "23px"},
                        "nav-link": {"color":"white","font-size": "20px", "text-align": "left", "margin":"0px", "--hover-color": "#00008B"}, ##selecting otion=dark blue,"color":"white"=for text
                        "nav-link-selected": {"background-color": "#8B0000"},} ##selected option in dark red color
                
                            )
        if app == "contact":
            contact.app()
        if app == "Account":
            account.app()    
        if app == 'about':
            about.app()  
        if app == 'Data-Insights':
            insights.app()   
             
      
             
    run()            
         