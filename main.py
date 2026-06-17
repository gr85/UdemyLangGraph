from dotenv import load_dotenv, find_dotenv


load_dotenv(find_dotenv(".env"))


def main():
    print("Hello from udemylanggraph!")


if __name__ == "__main__":
    main()
