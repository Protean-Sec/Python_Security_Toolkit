import socket
import ssl

#Temporary loop
while True:
    name_website = input("Enter a website name:  ").lower().strip()
    if name_website == "exit":
            print("Goodbye \n")
            break
# Safety net so bad domains or broken certificates don't crash the script
    try:
        #Step 1: Open a standard TCP connection to the website on port 443 (HTTPS)
        connection = socket.create_connection((name_website,443))

        #Step 2: Wrap that TCP pipe in TLS using default security rules and run the TLS handshake
        # server_hostname tells the server which site we want and checks the certificate matches that domain
        TSL_rules = ssl.create_default_context().wrap_socket(connection, server_hostname=name_website)

        #Step 3: Pull the server's digital certificate as a dictionary of details
        cert = TSL_rules.getpeercert()

        #Print the negotiated TLS version, the Certificate Authority (issuer), and the expiration date (notAfter)
        print(f"{name_website} uses {TSL_rules.version()}, issued by  {cert['issuer']}, expires on {cert['notAfter']} \n ")

        #IMPORTANT ALWAYS CLOSE encryption connections so we don't leave sockets hanging open
        TSL_rules.close()


    # Catch certificate failures (expired/fake), general TLS errors, or DNS lookup failures (bad domain)
    except (ssl.SSLCertVerificationError, ssl.SSLError, socket.gaierror):

        print(f"WARNING: Could not verify {name_website} (TLS handshake failed or site unreachable)\n ") 
        

# SSL SYNTAX REFERENCE:
# ssl.create_default_context() builds a pre-configured security setup loaded with
# your computer's list of trusted Certificate Authorities (CAs) and safe defaults.
# Chaining .wrap_socket(connection, server_hostname=name_website) takes an already
# open TCP socket, runs the TLS handshake over it, tells the server which domain
# you want (SNI), and verifies the certificate actually belongs to that domain.
# Once connected, .version() returns the TLS version used (like 'TLSv1.3'),
# .getpeercert() pulls the verified certificate as a Python dictionary so keys like
# 'issuer' (the CA) and 'notAfter' (expiration date) can be read, and .close() shuts
# the encrypted socket down cleanly. Finally, ssl.SSLCertVerificationError catches
# expired, fake, or mismatched certificates, while ssl.SSLError catches general
# TLS handshake failures.





 