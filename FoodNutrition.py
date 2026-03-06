import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
import random
st.set_page_config(page_title="Food Nutrition Dashboard",layout="wide")
st.markdown("""
<style>
            .food-card{
            border:1px solid #ff0000;
            border-radius:20px;
            padding:16px;
            margin-bottom:12px;}
            .food-card h3{
            margin: 0 0 6px 0;font-size:1rem;}
            .filter-note{
            border-left:3px solid #4ecdc4;
            padding:8px 12px;
            margin-bottom:16px}
</style>""",unsafe_allow_html=True)
Tortilla=pd.read_csv("FOODNUTRITION.csv")
max=Tortilla["Nutrition Density"].max()
Tortilla=Tortilla.dropna ()
Tortilla=Tortilla.drop_duplicates ()
Knorr=st.sidebar.radio ("Select Tab",["Homepage","Graphs","Interesting Facts"])
SciencyEjadaat=st.sidebar.selectbox ("Select your category.",Tortilla["Category"].unique())
st.sidebar.header("Filters")
MSWord,MSExcel=st.sidebar.slider ("Caloric Value.",
                              float(Tortilla["Caloric Value"].min ()),
                              float(Tortilla["Caloric Value"].max()),
                              (float (Tortilla["Caloric Value"].min()),float (Tortilla["Caloric Value"].max ())))
Panasonic=Tortilla[(Tortilla["Category"]==SciencyEjadaat)&(Tortilla["Caloric Value"]>=MSWord)&(Tortilla["Caloric Value"]<=MSExcel)]
if Knorr=="Homepage":
    st.title ("Food Nutrition")
    Display=Panasonic.reset_index(drop=True)
    Columns=st.columns(3)
    for I,row in Display.iterrows():
        Density=round((row["Nutrition Density"]/max)*100,1)
        Index=I%3
        with Columns[Index]:
            st.markdown(f"""
                        <div class="food-card">
                          <h3>{row["food"]}</h3>
                          <p style="margin:8px 0 4px 0;font-size:0.91rem;">
                             <b>🍞{row["Zinc"]:.1f}g</b>&nbsp;|&nbsp;
                             <b>🥜{row["Selenium"]:.1f}g</b>&nbsp;|&nbsp;
                             <b>🍊{row["Vitamin B11"]:.1f}g</b>&nbsp;|&nbsp;
                             <b>🍌{row["Dietary Fiber"]:.1f}g</b>&nbsp;|&nbsp;
                           </p>
                        </div>""",unsafe_allow_html=True)
elif Knorr=="Graphs":
    st.title("Graphs about Food")
    Column1,Column2,=st.columns(2)
    with Column1:
        plt.figure()
        plt.scatter(Panasonic["Sodium"],Panasonic["Protein"])
        plt.xlabel("Sodium")
        plt.ylabel ("Protein")
        st.pyplot(plt)
    with Column2:
        plt.figure ()
        plt.hist(Panasonic["Fat"],bins=8,alpha=0.5)
        plt.xlabel ("Fat")
        plt.ylabel("Count")
        plt.title ("Fats of food nutrition.")
        st.pyplot (plt)
    Column3,Column4=st.columns(2)
    Internet=Panasonic["Sugars"].value_counts().head(5)
    with Column3:
        plt.figure()
        plt.pie (Internet,labels=Internet.index,autopct="%1.1f%%")
        st.pyplot(plt)
    with Column4:
        plt.figure ()
        sns.countplot (x="Category",data=Panasonic)
        plt.xlabel ("Category")
        plt.ylabel ("Count")
        st.pyplot (plt)
    Column5,Column6=st.columns(2)
    with Column5:
        plt.figure()
        plt.plot(Panasonic["Iron"],Panasonic["Magnesium"])
        plt.xlabel("Iron")
        plt.ylabel("Magnesium")
        st.pyplot(plt)
    with Column6:
        Aqua=Panasonic.sort_values(by="Potassium",ascending=True).head(9)
        plt.figure ()
        plt.bar(Aqua["Copper"],Aqua["Potassium"])
        plt.xlabel("Copper")
        plt.ylabel ("Potassium")
        st.pyplot (plt)
elif Knorr=="Interesting Facts":
    st.title ("Interesting Facts")
    Column7,Column8=st.columns(2)
    Column7.metric("Total Foods",len(Panasonic))
    Column8.metric ("Average Caloric Value",Panasonic["Caloric Value"].mean())
    Nutrients=[
        f"💥 Highest Calories: {Panasonic.loc[Panasonic["Caloric Value"].idxmax(),"food"]}",
        f"💦 Lowest Water: {Panasonic.loc[Panasonic["Water"].idxmin(),"food"]}",
        f"🍎 Highest Iron: {Panasonic.loc[Panasonic["Iron"].idxmax(),"food"]}",
        f"🥥 Highest Calcium: {Panasonic.loc[Panasonic["Calcium"].idxmax(),"food"]}",
        f"🍅 Lowest Vitamin E: {Panasonic.loc[Panasonic["Vitamin E"].idxmin(),"food"]}",
        f"🥦 Lowest Vitamin K: {Panasonic.loc[Panasonic["Vitamin K"].idxmin(),"food"]}",
        f"🍜 Highest Carbohydrates : {Panasonic.loc[Panasonic["Carbohydrates"].idxmax(),"food"]}",
        f"🍰 Lowest Sugars : {Panasonic.loc[Panasonic["Sugars"].idxmin(),"food"]}",
        f"🍟 Lowest Cholesterol : {Panasonic.loc[Panasonic["Cholesterol"].idxmin(),"food"]}",
        f"🐟 Highest Protein : {Panasonic.loc[Panasonic["Protein"].idxmax(),"food"]}"
    ]
    KurKure=random.sample(Nutrients,4)
    st.write(KurKure[0])
    st.write(KurKure[1])
    st.write(KurKure[2])
    st.write(KurKure[3])
    GummyBears=st.button("Press Here")
    if GummyBears:
        st.balloons ()
        st.snow()