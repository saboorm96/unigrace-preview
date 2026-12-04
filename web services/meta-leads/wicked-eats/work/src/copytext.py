"""Single source for the caption copy. sheet.py prints it, qa.py checks captions.md against it.
Every price, item and day here comes from wickedeats.ca/wicked-dailies/ and /menus/ (read 2026-12-04)."""

CAPTIONS = [
    dict(key='a', file='a-thursday-tacos-tequila.jpg', kind='Feed post', title='Thursday Tacos & Tequila',
         price='$7',
         caption="Thursday just got Wicked. $7 Tacos & Tequila: brisket, shrimp or grilled chicken with slaw, pico, "
                 "salsa and sour cream. Order two or three, add a drink (tequila counts) and you're set. #getwicked",
         flag=None,
         fixes='The Thursday flyer, redone: one hero shot, one line of type, the day and the price.',
         check='$7 matches the Wicked Dailies page and his own flyer.'),
    dict(key='b', file='b-wednesday-burgerlicious.jpg', kind='Feed post', title='Wednesday Burgerlicious',
         price='$14.99',
         caption="Hump day, meet Burgerlicious. Our homemade Original or Impossible burger on a buttered bun, all the "
                 "fixin's and your pick of side. $14.99 on Wednesdays with a drink order. Now that's really Wicked. #getwicked",
         flag='[CHECK WITH ROBERT: price]',
         fixes='The burger deal with an actual burger in frame, and the price on the post.',
         check='The site shows three prices for this deal: $15.99 (page text), $14.99 (his flyer) and $13.99 (image description).'),
    dict(key='c', file='c-monday-game-night-pound-and-pint.jpg', kind='Feed post · game night', title='Monday Pound & Pint',
         price='$20.99',
         caption="Puck drops, wings land. Monday's Pound & Pint: a pound of Original Wicked Wings in your pick of our 16 "
                 "homemade sauces, with a tall cold domestic pint. $20.99. Bring the crew. \U0001F3D2 #getwicked",
         flag=None,
         fixes='Game night: wings, a pint and hockey on the screen behind.',
         check='$20.99 matches the page text, his flyer and the image description.'),
    dict(key='d', file='d-story-holiday-parties.jpg', kind='Story · December', title='Holiday parties',
         price=None,
         caption="Office party, hockey team or the whole family: bring the gang to Wicked this December. "
                 "Call 905-841-2EAT to book your group. \U0001F384 #getwicked",
         flag='[CHECK WITH ROBERT: does he take group or holiday bookings?]',
         fixes='A December story that asks for the booking, with the phone number big enough to read.',
         check='The site never mentions group or holiday bookings.'),
]

ON_IMAGE = {
    'a': ['THURSDAY', 'TACOS & TEQUILA', '$7'],
    'b': ['WEDNESDAY', 'BURGERLICIOUS', '$14.99'],
    'c': ['MONDAY', 'POUND & PINT', '$20.99'],
    'd': ['HOLIDAY PARTIES', '’TIS THE SEASON TO GET WICKED.', 'BOOK YOUR GROUP', '905-841-2EAT',
          'December at 15570 Yonge St, Aurora'],
}
