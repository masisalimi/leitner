from domain.entities.flashcard import Flashcard
from domain.enums.slot import Slot
from psycopg import Connection


class FlashcardRepository:

    def __init__(self, connection: Connection):
        self.connection = connection
         

    def add(self, card: Flashcard) -> Flashcard:
        with self.connection.cursor() as cursor:
            #cursor.execute(SQL_QUERY, PARAMETERS:tuple)
            cursor.execute(
                """
                INSERT INTO flashcard
                (user_id, current_slot, created_at, slot_entered_at, question, answer)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id
                """,
                (card.user_id, card.current_slot.slot_number, card.created_at, card.slot_entered_at, card.question, card.answer)               
                )  
            card.id = cursor.fetchone()[0]
        self.connection.commit() 
        return card

    def delete(self, user_id: int, card_id: int) -> bool:
        result = 0
        with self.connection.cursor() as cursor:
            cursor.execute(
            """
            DELETE FROM flashcard WHERE ID = %s AND USER_ID = %s 
            """,
            (card_id, user_id)
            )
            result = cursor.rowcount
        self.connection.commit()
        return result > 0

    def update(self, card: Flashcard) -> bool:
        pass

    def get_by_slot(self, user_id: int, slot: Slot) -> list[Flashcard]:
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT * FROM flashcard WHERE USER_ID = %s AND CURRENT_SLOT = %s
                """,
                (user_id, slot.slot_number)
            )
            rows =  cursor.fetchall()    
        return rows

    def get_by_user(self, user_id: int) -> list[Flashcard]:
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT * FROM flashcard WHERE USER_ID = %s 
                """,
                (user_id,)
            )
            rows = cursor.fetchall()         
        return rows 

    def get_by_card(self, user_id: int, card_id: int) -> Flashcard | None:
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT * FROM flashcard WHERE ID = %s AND USER_ID = %s
                """,
                (card_id, user_id)
            )
            row =  cursor.fetchone()       
        return row 

    def count_by_slot(self, user_id: int) -> dict[Slot, int]:
        pass
    
