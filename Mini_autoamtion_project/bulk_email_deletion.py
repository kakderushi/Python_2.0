import imaplib

# Gmail IMAP server
IMAP_SERVER = "imap.gmail.com"
EMAIL_ACCOUNT = "rushikeshkakde60@gmail.com"
APP_PASSWORD = "xdqfxpsavapidsou"   # Use your App Password, not Gmail password


def delete_unread_emails():
    try:
        # Connect to Gmail
        imap = imaplib.IMAP4_SSL(IMAP_SERVER)
        imap.login(EMAIL_ACCOUNT, APP_PASSWORD)

        # Select inbox
        imap.select("inbox")

        # Search for unread (unseen) emails
        status, messages = imap.search(None, "UNSEEN")

        if status != "OK":
            print("❌ Error while searching unread emails.")
            return

        email_ids = messages[0].split()

        if not email_ids:
            print("📭 No unread emails found.")
            return

        print(f"Found {len(email_ids)} unread emails. Deleting...")

        # Mark unread emails for deletion
        for eid in email_ids:
            imap.store(eid, "+FLAGS", "\\Deleted")

        # Permanently delete them
        imap.expunge()
        print(f"✅ Deleted {len(email_ids)} unread emails successfully!")

        # Close and logout
        imap.close()
        imap.logout()

    except Exception as e:
        print("⚠️ Error:", e)


if __name__ == "__main__":
    delete_unread_emails()
