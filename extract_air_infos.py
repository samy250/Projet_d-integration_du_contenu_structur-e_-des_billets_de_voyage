import json

from pyparsing import line

def check_file(path):
        try:
                with open(path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                print(f"Le fichier {path} a été ouvert avec succès.")
                return lines
        except FileNotFoundError:
                print(f"Erreur : Le fichier {path} n'a pas été trouvé.")
        except Exception as e:
                raise RuntimeError(f"Une erreur s'est produite lors de l'ouverture du fichier : {e}")

def extract_air_infos(path):
        dicto = {}
        lines = check_file(path)

        try:
                prefixes = ['A-', 'G-', 'D-', 'H-', 'I-', 'T-']
                dicto = {}
                dicto["segments"]=[]
                segment={}
                for line in lines:
                        for prefix in prefixes:
                                if line.startswith(prefix):
            # Traitement spécifique pour les lignes commençant par "A-"
                                        if prefix == 'A-':
                                                
                # On enlève le préfixe "A-" et on divise la ligne par les points-virgules
                                                parties = line[2:].strip().split(";")
                        # Vérifie qu'on a bien au moins deux parties pour éviter les erreurs   
                                                       
                                                dicto["ticketing_airline_name"] = parties[0].strip()
                                                dicto["airline_code"] = parties[1][:3].strip()
                                                dicto["airline_numeric_code"] = parties[1][3:].strip()
                # Traitement spécifique pour les lignes commençant par "G-"     
                                        if prefix == 'G-':
                                                
                                                parties = line[2:].strip().split(";")  
                                                dicto["international_sales_indicator"]=parties[1][0:5].strip()

                # Traitement spécifique pour les lignes commençant par "D-"
                                        if prefix == 'D-':
                                                parties = line[2:].strip().split(";")
                                                dicto["air_creation_date"] = parties[2][0:7].strip()

                # Traitement spécifique pour les lignes commençant par "I-"
                                        if prefix == 'I-':
                                                parties = line[2:].strip().split(";")
                                                dicto["passenger_number_in_pnr"]=parties[1][0:2].strip()
                                                dicto["passenger_number_in_pnr"]=parties[1][0:2].strip()

                # Traitement spécifique pour les lignes commençant par "H-"
                                        if prefix == 'H-':
                                               
                                                    
                                                parties=line[2:].strip().split(";")
                                                segment["tatoo_number_in_the_pnr"]=parties[0][0:].strip()
                                                segment["segment_number_in_the_pnr"]=parties[1][0:4].strip()
                                                segment["stopover_indicator"]=parties[1][4:5].strip()
                                                segment["origin_aiport_code"]=parties[1][5:].strip()
                                                segment["origin_city_name"]=parties[2][0:].strip()
                                                segment["destination_aiport_code"]=parties[3][0:].strip()
                                                segment["destination_city_name"]=parties[4][0:].strip()
                                                segment["airline-code"]=parties[5][0:6].strip()
                                                segment["flight_number"]=parties[5][6:11]
                                                segment["class_of_service"]=parties[5][11:13]
                                                segment["class_of_booking"]=parties[5][13:15]
                                                segment["departure_date"]=parties[5][15:20]
                                                segment["departure_time"]=parties[5][20:25]
                                                segment["arrival_time"]=parties[5][25:30]
                                                segment["arrival_date"]=parties[5][30:35]
                                                segment["status_code_and_number_in_party"]=parties[6][0:].strip()
                                                segment["pnr_status_code_and_number_in_party"]=parties[7][0:].strip()
                                                segment["meal_code"]=parties[8][0:].strip()
                                                segment["number_of_stops"]=parties[9][0:].strip()
                                                segment["equipment_type"]=parties[10][0:].strip()
                                                segment["entertainment_code"]=parties[11][0:].strip()
                                                segment["shared_designator_commuter_airline_name"]=parties[12][0:].strip()
                                                segment["baggage_allowance"]=parties[13][0:].strip()
                                                segment["check_in_terminal"]=parties[14][0:].strip()
                                                segment["check_in_time"]=parties[15][0:].strip()
                                                segment["electronic_ticket_segment_indicator"]=parties[16][0:].strip()
                                                segment["flight_duration_time"]=parties[17][0:].strip()
                                                segment["flight_non_smoking_indicator"]=parties[18][0:].strip()
                                                segment["geographical_mileage_from_inventory"]=parties[19][0:].strip()
                                                segment["real_e-ticket_coupon_number_in_total_set_of_tickets "]=parties[20][0:].strip()
                                                segment["real_e-ticket_coupon_number_in_individual_ticket "]=parties[21][0:].strip()
                                                segment["e-ticket_coupon_sequence_number"]=parties[22][0:].strip()
                                                dicto["segments"].append(segment) 

                                        # Traitement spécifique pour les lignes commençant par "T-"
                                        if prefix == 'T-':
                                                parties = line[2:].strip().split("-")
                                                
                                                dicto["ticket_type"]=parties[0][0:1].strip()
                                                dicto["numeric_airline_code"]=parties[0][1:].strip()
                                                dicto["ticket_number"]=parties[1][0:].strip()

                                                
                return dicto
        except Exception as e:
                raise RuntimeError(f"Une erreur s'est produite lors du chargement des informations : {e}")

def load_air_infos(path):
        try:
                dicto = extract_air_infos(path)

                if dicto:
                        print("the dict is present", dicto)
                        with open("dicto.json", "w", encoding="utf-8") as fichier:
                                json.dump(dicto, fichier, indent=4)
                        print("Les informations ont été extraites et enregistrées dans fichier.json.")
                else:
                        print("Aucune information à extraire.", dicto)
        except Exception as e:
                print(f"Une erreur s'est produite : {e}")
