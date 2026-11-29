# DevOps Engineering Project

Projekt demonstracyjny przedstawiający automatyzację procesu budowania i wdrażania aplikacji webowych w środowisku AWS z wykorzystaniem podejścia DevOps.

## Opis projektu

Projekt składa się z dwóch niezależnych aplikacji webowych:

- **InfoApp** – aplikacja wyświetlająca podstawowe informacje o usłudze, środowisku i wersji.
- **StatusApp** – aplikacja prezentująca status działania usługi.

Aplikacje zostały przygotowane w Pythonie z wykorzystaniem Flask i uruchamiane są w kontenerach Docker.

Infrastruktura jest tworzona za pomocą Terraform, a proces CI/CD realizowany jest przez GitHub Actions.

## Wykorzystane technologie

- Python i Flask
- Docker
- Terraform
- AWS ECS Fargate
- Amazon ECR
- Application Load Balancer (ALB)
- Amazon VPC
- AWS IAM i OIDC
- Amazon CloudWatch Logs
- GitHub Actions
- Pytest

## Architektura

Obie aplikacje działają jako niezależne usługi ECS Fargate. Obrazy kontenerów przechowywane są w osobnych repozytoriach Amazon ECR.

Application Load Balancer kieruje ruch na podstawie ścieżki:

- `/app1/*` – InfoApp
- `/app2/*` – StatusApp

Infrastruktura AWS jest zarządzana deklaratywnie za pomocą Terraform.

## CI/CD

Pipeline GitHub Actions automatyzuje proces wdrażania aplikacji:

1. Wykrywa zmiany w repozytorium.
2. Uruchamia odpowiednie testy jednostkowe.
3. Buduje obraz Docker.
4. Przesyła obraz do Amazon ECR.
5. Aktualizuje odpowiednią usługę ECS.

Uwierzytelnianie GitHub Actions w AWS odbywa się za pomocą OIDC, bez konieczności przechowywania długoterminowych kluczy dostępowych.

Wdrożenie jednej aplikacji nie wymaga ponownego wdrażania drugiej.

## Struktura repozytorium

```text
devops-engineering-project/
├── apps/
│   ├── infoapp/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── tests/
│   └── statusapp/
│       ├── app.py
│       ├── Dockerfile
│       └── tests/
├── terraform/
│   └── *.tf
├── .github/
│   └── workflows/
│       └── deploy.yml
└── README.md