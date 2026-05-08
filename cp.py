from flask import Flask, request, render_template, url_for
import pickle
import numpy as np
import json
import requests



app = Flask(__name__)
with open('C:/Users/SANDHYA RANI/Desktop/Crop Prediction/my_model.pkl', 'rb') as file:
    model = pickle.load(file)

@app.route("/")
def f():
    return render_template("index.html")

@app.route("/INSPECT")
def inspect():
    return render_template("INSPECT.html")


@app.route("/OUTPUT", methods=["GET", "POST"])
def output():
    if request.method == 'POST':
        var1 = request.form["N"]
        var2 = request.form["P"]
        var3 = request.form["K"]
        var4 = request.form["TEMP"]
        var5 = request.form["HMD"]
        var6 = request.form["PH"]
        var7 = request.form["RNF"]
        # Convert the input data into a numpy array
        predict_data = np.array([var1, var2, var3, var4, var5, var6, var7],dtype=float)
        predict_data=predict_data.reshape(1,-1)
        # Use the loaded model to make predictions
        predict1 = model.predict(predict_data)
        if predict1 == 0:                                                                                               
            crop_name = 'Apple(सेब)' 
            f_name='0,5-2 kg N-P-K 12-12-12 or 11-15-15 per young tree and 3-5 kg N-P-K 12-12-12 or 11-15-15 per mature tree.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 1: 
            crop_name = 'Banana(केला)'          		    
            f_name='A balanced fertilizer with a ratio of 5-10-10 or 8-12-12 is a good choice.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 2: 
            crop_name = 'Blackgram(काला चना)'  
            f_name='20 Kg/ha Nitrogen, 40 Kg/ha Phosphorous, 20 Kg/ha Potash and 20 Kg/ha Sulphur' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 3:
            crop_name = 'Chickpea(काबुली चना)'
            f_name='15-20 kg nitrogen (N) and 50-60 kg phosphorus (P) per ha.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 4: 
            crop_name = 'Coconut(नारियल)'  
            f_name='Organic Manure @50kg/palm or 30 kg green manure, 500 g N, 320 g P2O5 and 1200 g K2O/palm/year ' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 5: 
            crop_name = 'Coffee(कॉफ़ी)'  
            f_name='Use the 18-46-0, 18% nitrogen (N), 46% phosphorus (P), and 0% potassium (K) formula. Early harvest and abundant crops are achieved with DAP fertilizer.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name) 
        elif predict1 == 6:
            crop_name = 'Cotton(कपास)' 
            f_name='The fertilizer dose of 100:50:50 (NPK) kg/ha for irrigated cotton; 80 :40:40 (NPK) kg/ha for rainfed cotton hybrids and 50:25:25 NPK kg/ha both for desi and hirsutum varieties ' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 7:
            crop_name = 'Grapes(अंगूर)' 
            f_name='a ratio of 10-10-10 is sufficient' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 8:
            crop_name = 'Jute(जूट)' 
            f_name='40 to 80, 20 to 40, 20 to 40 kg/ha (olitorius) and 60 to 80, 30 to 40, 30 to 40 kg/ha (capsularis) of N:P:K respectively ' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 9:
            crop_name = 'Kidneybeans(राज़में)' 
            f_name=' N of 110 to 120 kg/ha and 60 kg of P2O5/ha ' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 10:
            crop_name = 'Lentil(मसूर की दाल)' 
            f_name='Nitrogen 20 kg. Phosphorus 40 kg. and Sulphur 20 kg. per hectare' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 11:
            crop_name = 'Maize(मक्का)' 
            f_name='a balanced application of 120:60:40 kg/ha of NPK is recommended.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 12:
            crop_name = 'Mango(आम)' 
            f_name='6-6-6 and 8-3-9-2, indicating 2 magnesium is recommended' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 13:
            crop_name = 'Mothbeans(मोठबीन)' 
            f_name='The applications of 10 kg N+40 kg P2O5 per hectare have proved the effective starter dose' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 14:
            crop_name = 'Mungbeans(मूंग)' 
            f_name='70 kg/ha of plant available nitrogen, phosphorus and potassium at the level of 100-100 PK kg ha‾1 is recommended' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 15:
            crop_name = 'Muskmelon(खरबूजा)' 
            f_name='FYM 20 t/ha, NPK 40:60:30 kg/ha as basal and N @ 40 kg/ha 30 days after sowing.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 16:
            crop_name = 'Orange(संतरा)' 
            f_name='a fertilizer with at least a 2-1-1 ratio, or twice as much nitrogen as phosphorus and potassium. ' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 17:
            crop_name = 'Papaya(पपीता)' 
            f_name=' use 14-14-14 products starting in the third month after planting. Use 4 ounces 14-14-14 per Papaya tree, once every four weeks.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 18:
            crop_name = 'Pigeonpeas(कबूतर के मटर)' 
            f_name='Apply 25 - 30 kg N, 40 - 50 k g P 2 O 5 , 30 kg K 2 O per ha area as Basal dose at the time of sowing.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 19:
            crop_name = 'Pomegranate(अनार)' 
            f_name='The recommended fertilizer dose is 600-700 g. N, 200-250 g. P2O5 and 200-250 g. K2O /tree/year.' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 20:
            crop_name = 'Rice(चावल)' 
            f_name=' Use N: P: K @ 50: 12: 12 kg / acre n form of urea @ 110kg / acre, SSP @ 75kg / acre and MOP @ 20kg / acre for Rice. ' 
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
        elif predict1 == 21:
            crop_name = 'Watermelon(तरबूज)' 
            f_name='FYM 20 t/ha, P 55 kg and K 55 kg as basal and N 55 kg/ha 30 days after sowing.'
            return render_template('OUTPUT.html', crop_name=crop_name, f_name=f_name)
		
    return render_template("OUTPUT.html")

if __name__ == "__main__":
    app.run(debug=False)
