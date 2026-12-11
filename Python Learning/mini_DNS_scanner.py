import socket
for i in range(0,5):
#Ask for a domain, convert it to lowercase, and trim extra spaces from the start and end
    name_website = input("Enter a website name:  ").lower().strip()

 #Run the lookup inside a safety net so a bad website name won't crash the script
    try: 
        # Ask DNS to translate the website name into its IPv4 address
        ip =  socket.gethostbyname(name_website)
        # Display the result using an f-string; \n adds a blank line afterward for spacing
        print(f" {name_website} is at {ip} \n ")
    except socket.gaierror:
        print("Could not find an IP for that site. \n")