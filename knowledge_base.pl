% ============================================================
% LAPTOP RECOMMENDATION EXPERT SYSTEM
% CSC462 Artificial Intelligence – Knowledge Base
% ============================================================

% --- FACTS ---
% Format: laptop(Name, Brand, Price_PKR, RAM_GB, Storage_GB, GPU, Battery_Hours, Weight_kg, Processor, Purpose).

laptop(dell_inspiron, dell, 85000, 8, 512, integrated, 7, 1.8, intel_i5, student).
laptop(hp_pavilion, hp, 95000, 8, 512, integrated, 6, 1.9, intel_i5, student).
laptop(lenovo_ideapad, lenovo, 75000, 4, 256, integrated, 8, 1.7, intel_i3, student).
laptop(acer_aspire, acer, 70000, 8, 512, integrated, 7, 2.0, amd_ryzen5, student).
laptop(asus_vivobook, asus, 90000, 8, 512, integrated, 9, 1.6, intel_i5, student).
laptop(acer_swift, acer, 130000, 8, 512, integrated, 11, 1.2, intel_i5, student).
laptop(dell_inspiron_15, dell, 110000, 16, 512, integrated, 7, 2.0, intel_i5, student).

laptop(macbook_air, apple, 280000, 8, 256, integrated, 15, 1.2, apple_m1, professional).
laptop(macbook_pro, apple, 450000, 16, 512, integrated, 18, 1.4, apple_m2, professional).
laptop(dell_xps, dell, 250000, 16, 512, nvidia_rtx3050, 8, 1.8, intel_i7, professional).
laptop(asus_zenbook, asus, 160000, 16, 512, integrated, 12, 1.3, intel_i7, professional).
laptop(msi_modern, msi, 145000, 16, 512, integrated, 9, 1.6, amd_ryzen7, professional).

laptop(hp_omen, hp, 200000, 16, 512, nvidia_rtx3060, 5, 2.4, intel_i7, gaming).
laptop(asus_rog, asus, 220000, 16, 1024, nvidia_rtx3070, 4, 2.3, amd_ryzen7, gaming).
laptop(lenovo_legion, lenovo, 195000, 16, 512, nvidia_rtx3060, 5, 2.5, intel_i7, gaming).
laptop(acer_nitro, acer, 150000, 8, 512, nvidia_rtx3050, 6, 2.2, amd_ryzen5, gaming).
laptop(msi_katana, msi, 170000, 16, 512, nvidia_rtx3060, 5, 2.3, intel_i5, gaming).
laptop(hp_pavilion_gaming, hp, 160000, 8, 512, nvidia_rtx3050, 5, 2.1, intel_i5, gaming).

laptop(hp_elitebook, hp, 180000, 16, 512, integrated, 12, 1.4, intel_i7, business).
laptop(dell_latitude, dell, 160000, 8, 256, integrated, 10, 1.3, intel_i5, business).
laptop(lenovo_thinkpad, lenovo, 200000, 16, 512, integrated, 14, 1.4, intel_i7, business).
laptop(surface_pro, microsoft, 230000, 8, 256, integrated, 13, 0.9, intel_i5, business).
laptop(asus_expertbook, asus, 170000, 16, 512, integrated, 15, 1.3, intel_i7, business).

laptop(hp_spectre, hp, 270000, 16, 512, integrated, 17, 1.3, intel_i7, premium).
laptop(lenovo_yoga, lenovo, 190000, 16, 512, integrated, 14, 1.4, intel_i7, premium).


% --- RULES ---

% Rule 1: Recommend for a student (affordable, basic specs)
recommend(Laptop, student) :-
    laptop(Laptop, _, Price, _, _, _, _, _, _, Purpose),
    (Purpose = student ; Purpose = budget),
    Price < 120000.

% Rule 2: Recommend for gaming (needs dedicated GPU and good RAM)
recommend(Laptop, gaming) :-
    laptop(Laptop, _, _, RAM, _, GPU, _, _, _, _),
    GPU \= integrated,
    RAM >= 16.

% Rule 3: Recommend for professional work (high RAM + storage + powerful CPU)
recommend(Laptop, professional) :-
    laptop(Laptop, _, _, RAM, Storage, _, _, _, Processor, _),
    RAM >= 16,
    Storage >= 512,
    (Processor = intel_i7 ; Processor = amd_ryzen7 ; Processor = apple_m1 ; Processor = apple_m2).

% Rule 4: Recommend for business (long battery life is important)
recommend(Laptop, business) :-
    laptop(Laptop, _, _, _, _, _, Battery, _, _, Purpose),
    (Purpose = business ; Purpose = professional),
    Battery >= 10.

% Rule 5: Check if a laptop fits within a given budget
affordable(Laptop, Budget) :-
    laptop(Laptop, _, Price, _, _, _, _, _, _, _),
    Price =< Budget.

% Rule 6: A laptop is portable if it weighs 1.5 kg or less
portable(Laptop) :-
    laptop(Laptop, _, _, _, _, _, _, Weight, _, _),
    Weight =< 1.5.

% Rule 7: A laptop has good battery if it lasts 10+ hours
good_battery(Laptop) :-
    laptop(Laptop, _, _, _, _, _, Battery, _, _, _),
    Battery >= 10.

% Rule 8: Good for video editing (needs 16GB RAM and large storage)
good_for_editing(Laptop) :-
    laptop(Laptop, _, _, RAM, Storage, _, _, _, _, _),
    RAM >= 16,
    Storage >= 512.

% Rule 9: Good for programming
good_for_programming(Laptop) :-
    laptop(Laptop, _, _, RAM, _, _, _, _, Processor, _),
    RAM >= 8,
    (Processor = intel_i5 ; Processor = intel_i7 ; Processor = amd_ryzen5 ; Processor = amd_ryzen7).

% Rule 10: Best match — combines purpose and budget together
best_match(Laptop, Purpose, Budget) :-
    recommend(Laptop, Purpose),
    affordable(Laptop, Budget).

% Rule 11: Premium laptop (expensive, high specs, long battery)
premium_pick(Laptop) :-
    laptop(Laptop, _, Price, RAM, _, _, Battery, _, _, _),
    Price > 200000,
    RAM >= 16,
    Battery >= 10.

% Rule 12: Travel-friendly (light AND long battery)
travel_friendly(Laptop) :-
    portable(Laptop),
    good_battery(Laptop).

% Rule 13: Value for money (decent specs at a low price)
value_pick(Laptop) :-
    laptop(Laptop, _, Price, RAM, Storage, _, Battery, _, _, _),
    Price < 150000,
    RAM >= 8,
    Storage >= 512,
    Battery >= 7.

% Rule 14: Budget gaming laptop
budget_gaming(Laptop) :-
    laptop(Laptop, _, Price, _, _, GPU, _, _, _, _),
    GPU \= integrated,
    Price < 180000.

% Rule 15: Apple laptops only
apple_laptop(Laptop) :-
    laptop(Laptop, apple, _, _, _, _, _, _, _, _).

% Rule 16: Show full details of a laptop
explain(Laptop) :-
    laptop(Laptop, Brand, Price, RAM, Storage, GPU, Battery, Weight, Processor, Purpose),
    format("~n== ~w ==~n", [Laptop]),
    format("Brand     : ~w~n", [Brand]),
    format("Price     : PKR ~w~n", [Price]),
    format("RAM       : ~w GB~n", [RAM]),
    format("Storage   : ~w GB~n", [Storage]),
    format("GPU       : ~w~n", [GPU]),
    format("Battery   : ~w hours~n", [Battery]),
    format("Weight    : ~w kg~n", [Weight]),
    format("Processor : ~w~n", [Processor]),
    format("Best for  : ~w~n", [Purpose]).