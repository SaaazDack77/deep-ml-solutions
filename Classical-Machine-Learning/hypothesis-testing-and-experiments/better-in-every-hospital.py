def treatment_effect(hospitals):
    # hospitals: one row per hospital, [treated_recovered, treated_total, untreated_recovered, untreated_total] (a list of lists)
    # return how much the treatment changes the recovery rate, e.g. 0.1 for 10 points better, -0.1 for worse
    
    total_patients = 0
    expected_treated_recoveries = 0.0
    expected_untreated_recoveries = 0.0

    for t_rec, t_tot, u_rec, u_tot in hospitals:
        hospital_total = t_tot + u_tot
        total_patients += hospital_total

        treated_rate = t_rec / t_tot
        untreated_rate = u_rec / u_tot

        expected_treated_recoveries += treated_rate * hospital_total
        expected_untreated_recoveries += untreated_rate * hospital_total

    if total_patients == 0:
        return 0.0

    return (expected_treated_recoveries - expected_untreated_recoveries) / total_patients

# Bu fonksiyon, hastaneler arası hasta ağırlığı farklarından kaynaklanan Simpson Paradoksunu ortadan kaldırarak tedavinin iyileşme oranı üzerindeki gerçek etkisini (tedavili ve tedavisiz senaryoların farkını) döndürür.
# This function returns the true effect of the treatment on the recovery rate (the difference between treated and untreated scenarios) by eliminating Simpson's Paradox caused by differences in patient weights across hospitals.