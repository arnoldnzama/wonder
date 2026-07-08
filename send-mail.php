<?php
/**
 * Wonder Consulting RH — Script d'envoi de formulaire de contact
 * Destinataire : contact@wonderconsultingrh.com
 */

header('Content-Type: application/json; charset=utf-8');

// Uniquement les requêtes POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode([
        'status' => 'error',
        'message' => 'Méthode non autorisée. Seul le protocole POST est accepté.'
    ]);
    exit;
}

// Récupération et nettoyage des données de formulaire
$prenom = isset($_POST['prenom']) ? strip_tags(trim($_POST['prenom'])) : '';
$nom = isset($_POST['nom']) ? strip_tags(trim($_POST['nom'])) : '';
$entreprise = isset($_POST['entreprise']) ? strip_tags(trim($_POST['entreprise'])) : '';
$email = isset($_POST['email']) ? filter_var(trim($_POST['email']), FILTER_SANITIZE_EMAIL) : '';
$telephone = isset($_POST['telephone']) ? strip_tags(trim($_POST['telephone'])) : '';
$pays = isset($_POST['pays']) ? strip_tags(trim($_POST['pays'])) : '';
$expertise = isset($_POST['expertise']) ? strip_tags(trim($_POST['expertise'])) : '';
$message_content = isset($_POST['message']) ? strip_tags(trim($_POST['message'])) : '';

// Validation des champs obligatoires
if (empty($prenom) || empty($nom) || empty($entreprise) || empty($email) || empty($telephone) || empty($pays) || empty($expertise) || empty($message_content)) {
    http_response_code(400);
    echo json_encode([
        'status' => 'error',
        'message' => 'Veuillez remplir tous les champs obligatoires (*).'
    ]);
    exit;
}

// Validation de l'email
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode([
        'status' => 'error',
        'message' => 'L\'adresse email saisie n\'est pas valide.'
    ]);
    exit;
}

// Destinataire et sujet
$to = 'contact@wonderconsultingrh.com';
$subject = '=?UTF-8?B?' . base64_encode('Nouveau message de contact - Wonder Consulting RH') . '?=';

// Construction du corps du message en HTML
$boundary = uniqid('np');
$headers = "MIME-Version: 1.0\r\n";
$headers .= "From: Wonder Consulting RH <noreply@wonderconsultingrh.com>\r\n";
$headers .= "Reply-To: $prenom $nom <$email>\r\n";
$headers .= "Content-Type: text/html; charset=UTF-8\r\n";

$body = "
<html>
<head>
  <style>
    body { font-family: Arial, sans-serif; line-height: 1.6; color: #2E2E2E; }
    .container { max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #E5E7EB; border-radius: 8px; }
    .header { background-color: #6F2D8F; color: #FFFFFF; padding: 15px; border-radius: 8px 8px 0 0; text-align: center; }
    .content { padding: 20px; }
    .field { margin-bottom: 15px; }
    .label { font-weight: bold; color: #6F2D8F; }
    .footer { margin-top: 20px; font-size: 0.8rem; color: #6B7280; text-align: center; border-top: 1px solid #E5E7EB; padding-top: 15px; }
  </style>
</head>
<body>
  <div class='container'>
    <div class='header'>
      <h2>Nouveau message de contact</h2>
    </div>
    <div class='content'>
      <div class='field'><span class='label'>Prénom & Nom :</span> $prenom $nom</div>
      <div class='field'><span class='label'>Entreprise :</span> $entreprise</div>
      <div class='field'><span class='label'>Email :</span> <a href='mailto:$email'>$email</a></div>
      <div class='field'><span class='label'>Téléphone :</span> $telephone</div>
      <div class='field'><span class='label'>Pays :</span> $pays</div>
      <div class='field'><span class='label'>Domaine d'expertise :</span> $expertise</div>
      <div class='field'>
        <span class='label'>Message :</span><br>
        <p style='white-space: pre-wrap; background-color: #F7F8FA; padding: 15px; border-radius: 4px; border: 1px solid #E5E7EB;'>$message_content</p>
      </div>
    </div>
    <div class='footer'>
      Ce message a été envoyé depuis le formulaire de contact officiel de Wonder Consulting RH.<br>
      &copy; " . date('Y') . " Wonder Consulting RH. Tous droits réservés.
    </div>
  </div>
</body>
</html>
";

// Envoi de l'email
if (mail($to, $subject, $body, $headers)) {
    echo json_encode([
        'status' => 'success',
        'message' => 'Votre message a été envoyé avec succès. Nous vous répondrons sous 24h.'
    ]);
} else {
    http_response_code(500);
    echo json_encode([
        'status' => 'error',
        'message' => 'Une erreur est survenue lors de l\'envoi de votre message. Veuillez réessayer ultérieurement.'
    ]);
}
?>
