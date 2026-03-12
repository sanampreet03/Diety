from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import UserHealth
import random


# ---------------------------
# Signup
# ---------------------------
def signup(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {"error": "Username already exists"})

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)

        return redirect("diet")

    return render(request, "signup.html")


# ---------------------------
# Login
# ---------------------------
def user_login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("diet")

    return render(request, "login.html")


# ---------------------------
# Logout
# ---------------------------
def user_logout(request):
    logout(request)
    return redirect("login")


# ---------------------------
# Diet calculator page
# ---------------------------
@login_required
def diet(request):
    return render(request, "diet.html")


# ---------------------------
# Result page (calculation)
# ---------------------------
@login_required
def result(request):

    if request.method == "POST":

        age = int(request.POST["age"])
        weight = float(request.POST["weight"])
        height = float(request.POST["height"])
        goal = request.POST["goal"]

        # save goal in session (IMPORTANT)
        request.session["goal"] = goal

        # BMI
        height_m = height / 100
        bmi = weight / (height_m ** 2)

        # Calories formula
        calories = (10 * weight) + (6.25 * height) - (5 * age) + 5

        if goal == "lose":
            calories -= 300
        elif goal == "gain":
            calories += 300

        # Macronutrients
        protein = (calories * 0.30) / 4
        carbs = (calories * 0.40) / 4
        fat = (calories * 0.30) / 9

        # Meal distribution
        breakfast = calories * 0.25
        lunch = calories * 0.35
        dinner = calories * 0.30
        snacks = calories * 0.10

        # Water intake
        water = weight * 0.033

        # Save to database
        UserHealth.objects.create(
            user=request.user,
            age=age,
            weight=weight,
            height=height,
            goal=goal,
            calories=int(calories),
            bmi=round(bmi, 2),
            water_intake=round(water, 2)
        )

        context = {
            "calories": int(calories),
            "bmi": round(bmi, 2),
            "protein": int(protein),
            "carbs": int(carbs),
            "fat": int(fat),
            "breakfast": int(breakfast),
            "lunch": int(lunch),
            "dinner": int(dinner),
            "snacks": int(snacks),
            "water": round(water, 2),
            "goal": goal
        }

        return render(request, "result.html", context)

    return redirect("diet")
# ---------------------------
# Diet plan page
# ---------------------------
@login_required
def diet_plan(request):

    goal = request.session.get("goal")

    breakfast_options = [
        ("Oatmeal with berries", "https://images.unsplash.com/photo-1517673132405-a56a62b18caf"),
        ("Boiled eggs with toast", "https://images.unsplash.com/photo-1525351484163-7529414344d8"),
        ("Greek yogurt with fruit", "https://images.unsplash.com/photo-1488477181946-6428a0291777"),
        ("Banana smoothie bowl", "https://images.unsplash.com/photo-1490474418585-ba9bad8fd0ea")
    ]

    lunch_options = [
        ("Grilled chicken with vegetables", "https://images.unsplash.com/photo-1546069901-ba9599a7e63c"),
        ("Rice with salmon", "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38"),
        ("Chicken salad bowl", "https://images.unsplash.com/photo-1551183053-bf91a1d81141"),
        ("Quinoa veggie bowl", "https://images.unsplash.com/photo-1512621776951-a57141f2eefd")
    ]

    dinner_options = [
        ("Steak with potatoes", "https://images.unsplash.com/photo-1551183053-bf91a1d81141"),
        ("Grilled fish with salad", "https://images.unsplash.com/photo-1504674900247-0877df9cc836"),
        ("Chicken pasta", "https://images.unsplash.com/photo-1525755662778-989d0524087e"),
        ("Vegetable stir fry", "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80")
    ]

    snack_options = [
        ("Yogurt and nuts", "https://images.unsplash.com/photo-1488477181946-6428a0291777"),
        ("Fruit bowl", "https://images.unsplash.com/photo-1619566636858-adf3ef46400b"),
        ("Protein bar", "https://images.unsplash.com/photo-1604908554025-536c0f2b3c9b"),
        ("Peanut butter toast", "https://images.unsplash.com/photo-1509440159596-0249088772ff")
    ]

    breakfast = random.choice(breakfast_options)
    lunch = random.choice(lunch_options)
    dinner = random.choice(dinner_options)
    snacks = random.choice(snack_options)

    context = {
        "breakfast": breakfast[0],
        "breakfast_img": breakfast[1],
        "lunch": lunch[0],
        "lunch_img": lunch[1],
        "dinner": dinner[0],
        "dinner_img": dinner[1],
        "snacks": snacks[0],
        "snacks_img": snacks[1],
    }

    return render(request, "diet_plan.html", context)
# ---------------------------
# Progress page
# ---------------------------
@login_required
def progress(request):

    data = UserHealth.objects.filter(user=request.user).order_by('-created_at')

    return render(request, "progress.html", {"data": data})