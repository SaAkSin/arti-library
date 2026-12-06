struct TicketBatch {
    ticket: u8,
}

impl Iterator for TicketBatch {
    type Item = u8;

    fn next(&mut self) -> Option<Self::Item> {
        if self.ticket > 4 {
            return None;
        }
        let ticket = self.ticket;
        self.ticket += 1;
        Some(ticket)
    }
}

fn main() {
    let mut batch = TicketBatch { ticket: 2 };
    for ticket in &mut batch {
        println!("{}", ticket);
    }
    println!("{}", if batch.next().is_none() { "종료" } else { "계속" });
}
