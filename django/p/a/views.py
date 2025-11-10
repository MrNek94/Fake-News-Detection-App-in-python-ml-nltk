from django.shortcuts import render
import joblib
model=joblib.load('models/fakenews.joblib')

# Create your views here.
def index(request):
    if request.method=="POST":
        news=request.POST.get('news')
        prediction=model.predict([news])[0]
        if prediction==0:
            prediction="News is fake"
        else:
            prediction="News is Real"

        context={'data':news,'result':prediction}
        return render(request,"index.html",context)
        
    return render(request,"index.html")



