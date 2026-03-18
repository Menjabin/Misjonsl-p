import csv, subprocess

def read_sponsorships(filepath):
    '''
    Read and return a list of sponsorships from a CSV file.
    NOTE: This function expects the columns to match those in 'test.csv'.
    '''
    sponsorships = []

    with open(filepath, newline='\n') as csvfile:
        reader = csv.reader(csvfile)
        next(reader, None)
        for row in reader:
            sponsorships.append({
                'name'  : row[1],
                'number': row[2],
                'type'  : row[3],
                'amount': row[4],
                'rounds': row[5]
            })

    return sponsorships

def generate_messages(sponsorships):
    '''
    Generate nice messages from the given list of sponsorships.
    Returns a list of messages together with the correct phone numbers.
    '''
    messages = []

    for sponsorship in sponsorships:
        if (sponsorship['type'].lower() == 'rundebeløp'):
            amount_message = f'Det endelige beløpet på {int(sponsorship['amount']) * int(sponsorship['rounds'])}kr'
        else:
            amount_message = f'Beløpet'
        amount_message += ' kan vippses til #13209 og merkes med "Misjonsløp". '

        message = (
            f'Hei! Du har sponset {sponsorship['name']} i misjonsløpet til ungdomsarbeidet YA. ' +
            f'Du valgte å sponse med et {sponsorship['type'].lower()} på {sponsorship['amount']}kr. ' +
            amount_message +
            f'Tusen takk for din støtte!'
        )

        messages.append({
            'number' : sponsorship['number'],
            'content': message
        })

    return messages

def send_message(number, content):
    '''
    Call the sendMessage script to send the given message to the target phone number
    using the standard SMS protocol.
    NOTE: Do NOT use the iMessage protocol, as it breaks when messaging Android users.
    '''
    subprocess.run(['osascript', 'sendMessage.applescript', number, content])

if __name__ == '__main__':
    sponsorships = read_sponsorships('test.csv')
    messages = generate_messages(sponsorships)
    for message in messages:
        send_message(message['number'], message['content'])
