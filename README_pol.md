# elasf_fc

Wyznaczanie granicznego rzeczywistego współczynnika bezpieczeństwa w warunkach zmęczenia (elasf_fc).

by MJB  
2026-03-21

Celem repozytorium elasf_fc jest wyznaczanie granicznego rzeczywistego współczynnika bezpieczeństwa w warunkach zmęczenia dla analizowanych próbek i wariantów geometrii w oparciu o trójosiowość stanu naprężenia. Do tego celu zastosowano uczenie maszynowe (ML) - dwa zadania - regresji i regresji wektorów nośnych. W wyniku analiz otrzymywany jest współczynnik kształtu karbu α, który służy do wyznaczania granicznego rzeczywistego współczynnika w warunkach zmęczenia δ. Patrz: https://www.astrj.com/pdf-214338-135376?filename=Analysis-of-the-stress-tr.pdf.  

​Dokument opisuje zalecaną kolejność wykonywania programów oraz przygotowania danych na podstawie schematu przepływu analiz przedstawionego w załączonym diagramie - ml_analyses_diagram.pdf.  

Projekt ten jest związany z innym - fem_mcip, w którym wykonano obliczenia z użyciem metody elementów skończonych. W ich wyniku uzyskano zestaw danych, między innymi zestaw trójosiowości stanu naprężenia, który posłużył do szacowania współczynnika kształtu karbu α.  

Uwaga: ```bash ...``` oznacza by skorzystać z powłoki bash.
Uwaga: ```python ...``` oznacza część programu w języku Python.

### ### ### ### ###
1. Wyznaczenie zadania i celu
### ### ### ### ###

1.1. Wyznacz zadania i cele symulacji.  
1.2. Wyznacz podstawy działań, w tym weryfikacji i walidacji wyników.  
1.3. Przeanalizuj dane próbek.

### ### ### ### ###
2. Zasoby
### ### ### ### ###

Uwaga: Schemat tworzenia zasobów ukazano w pliku ml_analyses_diagram.pdf.  
Uwaga: Jeżeli przygotowano środowisko według zaleceń znajdujących się w projekcie fem_mcip to punkty 2.1., 2.2., 2.4.1., 2.4.2. i 2.4.3. można pominąć. Pamiętaj o instalacji biblioteki scikit-learn (załącznik A.6).

2.1. Zainstaluj wymagany system operacyjny np. Kubuntu.  
2.1.1. Kubuntu: https://cdimage.ubuntu.com/kubuntu/releases/24.04.4/release/.

Uwaga: Użyto wersji: 24.04.4.

2.2. Zainstaluj środowisko Miniconda: https://repo.anaconda.com/miniconda/.

Uwaga: Użyto wersji: py312_24.7.1-0.  
Uwaga: Szczegółowy opis instalacji i konfiguracji środowiska Miniconda znajduje się w załączniku A.

2.3. Utwórz katalog główny np. elasf_fc dla potrzeb analiz. Wymagana kontrola wolnej przestrzeni na dysku. Dane do zadań ML, czyli pliki tekstowe umieszczone w katalogu round_specimen_a1_salome_txts zajmują około 1 GB.

Uwaga: Zaleca się instalację w katalogu np. home/user/analyses/elasf_fc - zamiast ciągu "user" użyj Twoich danych np. "john_smith".

2.4. Zainstaluj gita. Została wybrana instalacja wersji systemu dostępnego bezpośrednio z zasobów gita.  
2.4.1. Dodaj repozytorium gita:

```bash
sudo add-apt-repository ppa:git-core/ppa
```

2.4.2. Zaktualizuj repozytoria apt:

```bash
sudo apt update
```

2.4.3. Zainstaluj gita poleceniem:

```bash
sudo apt install git
```

2.4.4. Pobieranie zasobów z GitHub.

```bash
git clone https://github.com/ennamepro/elasf_fc.git
```

2.5. Jeżeli nie chcesz korzystać z git, możesz ręcznie przygotować wszystkie wymagane katalogi np. poleceniem `mkdir arch_histograms`.  
2.5.1. arch_histograms  
2.5.2. ml_br_ur_triaxes  
2.5.3. round_specimen_a1_salome_txts  

Uwaga: Przykład struktury katalogu głównego zawarto w powyższym repozytorium GitHub.  
Uwaga: Pamiętaj by skopiować wszystkie pliki z repozytorium do katalogu na Twoim komputerze, łącznie z plikami tekstowymi w katalogu round_specimen_a1_salome_txts.

### ### ### ### ###
3. Przygotowania
### ### ### ### ###

3.1. Punktem wejściowym są dane tekstowe z analiz FEM, które należy zgromadzić w podkatalogu katalogu roboczego projektu - round_specimen_a1_salome_txts.  
3.2. Przed uruchomieniem obliczeń ML zaleca się wykonanie wizualizacji koncentratora naprężeń, aby sprawdzić poprawność wyników źródłowych i kompletność danych wejściowych. Służą do tego celu:  
- round_specimen_a1_stress_concentrator_mpl_all.py,  
- round_specimen_a1_stress_concentrator_ply_all.py.

3.3. Program `ml_data_collection_a1_eng.py` służy do zebrania i uporządkowania danych celem dalszego przetwarzania ML.  
3.4. Program `ml_data_min_mean_max_a1_eng.py` przygotowuje zestawienie statystyk opisowych, w szczególności wartości minimalnych, średnich i maksymalnych w kolumnach.  
3.5. Program `ml_model_regression_intr_coef_a1_eng.py` realizuje zadanie regresji i zapisuje parametry modelu regresyjnego.  
3.6. Program `ml_model_classification_coef_a1_eng.py` realizuje zadanie SVR i umożliwia zapis parametrów modelu, w tym wektorów nośnych i współczynników funkcji decyzyjnej.

### ### ### ### ###
4. Zalecenia
### ### ### ### ###

4.1. Dane wejściowe do analiz ML powinny pochodzić z katalogu `round_specimen_a1_salome_txts`. Patrz punkt 5.2.  
4.2. Zestawy danych pośrednich i wynikowych są tworzone kolejno przez aplikacje zbierające dane, obliczające statystyki oraz wykonujące modele regresyjne.  
4.3. Zaleca się zachowanie tej samej kolejności uruchamiania programów jak na diagramie, ponieważ każdy kolejny etap wykorzystuje wyniki etapu poprzedniego.  
4.4. Przed rozpoczęciem analizy należy sprawdzić poprawność ścieżek dostępu do danych, interpreterów oraz bibliotek wymaganych przez skrypty.  
4.5. Dla zachowania spójności wyników zaleca się wykonywanie wszystkich kroków w jednym środowisku roboczym i w tej samej strukturze katalogów.  
4.6. Jeżeli którykolwiek etap zakończy się błędem, należy najpierw zweryfikować kompletność danych wejściowych wygenerowanych przez etap poprzedni.

### ### ### ### ###
5. Wykonywanie analiz
### ### ### ### ###

Uwaga: Schemat wykonywania obliczeń: ml_analyses_diagram.pdf.

5.1. Rozpocznij analizę.  
5.2. Zbierz dane do analiz ML. Przykładowo skopiuj katalog `round_specimen_a1_salome_txts` z analiz `fem_mcip`.  
5.3. Wizualizuj koncentrator naprężeń.  
5.3.1. Uruchom aplikacje:

```bash
python round_specimen_a1_stress_concentrator_mpl_all.py
python round_specimen_a1_stress_concentrator_ply_all.py
```

5.4. Przygotuj dane do analiz ML.  
5.4.1. Uruchom aplikację:

```bash
python ml_data_collection_a1_eng.py
```

5.5. Oblicz wartości minimalne, średnie i maksymalne w kolumnach.  
5.5.1. Uruchom aplikację:

```bash
python ml_data_min_mean_max_a1_eng.py
```

5.6. Wykonaj analizę regresji.  
5.6.1. Uruchom aplikację:

```bash
python ml_model_regression_intr_coef_a1_eng.py
```

5.7. Wykonaj analizę regresji wektorów nośnych.  
5.7.1. Uruchom aplikację:

```bash
python ml_model_classification_coef_a1_eng.py
```

5.8. Poddaj otrzymane wyniki weryfikacji i walidacji. Skorzystaj z następujących zasobów:  
5.8.1. Wizualizacji współczynnika kształtu karbu α - pliki:  
- round_specimen_a1_stress_concentrator.html,  
- round_specimen_a1_stress_concentrator.svg.

5.8.2. Korelacji pomiędzy współczynnikami modelu - promień próbki, promień karbu oraz miary statystyczne - mapa ciepła, plik:  
- round_specimen_a1_data_frame_heat_diagram_eng.svg. 

5.8.3. Histogramów rozkładu trójosiowości stanu naprężenia dla każdej z próbek - katalog: arch_histograms.

5.8.4. Plików z kolumnami i wierszami zawierającymi wyniki:  
- round_specimen_a1_data_frame_raw_eng.csv,  
- round_specimen_a1_data_frame_raw_eng.txt,  
- round_specimen_a1_data_frame_raw_eng_min_mean_max.csv,  
- round_specimen_a1_data_frame_raw_eng_min_mean_max.txt,  
- round_specimen_a1_data_frame_reg_eng_min_mean_max_intr_coef.csv,  
- round_specimen_a1_data_frame_reg_eng_min_mean_max_intr_coef.txt,  
- round_specimen_a1_data_frame_svg_eng_min_mean_max_intr_coef.csv,  
- round_specimen_a1_data_frame_svg_eng_min_mean_max_intr_coef.txt.

### ### ### ### ###
Załącznik A. Instalacja i konfiguracja środowiska Miniconda
### ### ### ### ###

A.1. Pełny opis dostępu do zasobów, ich instalacji i konfiguracji znajduje się tutaj:

https://www.anaconda.com/docs/getting-started/miniconda/install/linux-install#wget

A.2. Po pobraniu pakietu np. Miniconda3-py312_24.7.1-0-Linux-x86_64.sh nadaj mu atrybut execute np. `chmod a+x Miniconda3-py312_24.7.1-0-Linux-x86_64.sh`.

A.3. Uruchom plik Miniconda3-py312_24.7.1-0-Linux-x86_64.sh i wykonaj wszystkie kroki sugerowane przez instalator.

A.4. Utwórz wymagane środowisko z interpreterem Python 3.11.

```bash
conda create -n py311 python=3.11
```

Uwaga: Środowisko Miniconda 26.1.1-1 z dnia 2026-03-04 zawiera następujące interpretery Pythona: 3.13.12, 3.12.12, 3.11.14, 3.10.19

A.5. Aktywuj utworzone środowisko:

```bash
conda activate py311
```

A.6. Zainstaluj wymagane pakiety:

```bash
conda install scikit-learn=1.6.1
conda install spyder=6.0.7
```

### ### ### ### ###
Uwaga końcowa
### ### ### ### ###

To repozytorium jest częścią projektu opisanego między innymi tu: https://www.astrj.com/Analysis-of-the-stress-triaxiality-impact-on-the-fatigue-strength-of-a-structural,214338,0,2.html  

Jeśli uznasz za stosowne wspomnij w spisie Twoich źródeł o wykorzystaniu zasobów tego repozytorium.
